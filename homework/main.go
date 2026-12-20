package main

import (
	"bufio"
	"errors"
	"flag"
	"fmt"
	"io"
	"io/fs"
	"os"
	"path/filepath"
	"sort"
	"strings"
	"sync"
	"text/tabwriter"
	"unicode/utf8"
)

// Stats хранит количество строк, слов и символов в текстовом файле.
type Stats struct {
	Lines int
	Words int
	Chars int
}

// Result объединяет путь файла, статистику и возможную ошибку чтения.
type Result struct {
	Path  string
	Stats Stats
	Err   error
}

// analyzeFile читает файл построчно, поэтому не загружает его целиком в память.
// Слова разделяются пробельными символами, в число символов входят переводы строк.
func analyzeFile(path string) (Stats, error) {
	file, err := os.Open(path)
	if err != nil {
		return Stats{}, err
	}
	defer file.Close()

	reader := bufio.NewReader(file)
	var stats Stats
	for {
		// ReadString возвращает последнюю строку даже при отсутствии '\n'.
		line, readErr := reader.ReadString('\n')
		if len(line) > 0 {
			if !utf8.ValidString(line) {
				return Stats{}, errors.New("файл не в кодировке UTF-8")
			}
			stats.Lines++
			stats.Words += len(strings.Fields(line))
			// RuneCountInString считает символы Unicode, включая кириллицу.
			stats.Chars += utf8.RuneCountInString(line)
		}
		if errors.Is(readErr, io.EOF) {
			return stats, nil
		}
		if readErr != nil {
			return Stats{}, readErr
		}
	}
}

// findTextFiles рекурсивно собирает обычные .txt-файлы в указанной папке.
func findTextFiles(dir string) ([]string, error) {
	info, err := os.Stat(dir)
	if err != nil {
		return nil, err
	}
	if !info.IsDir() {
		return nil, fmt.Errorf("%s: требуется папка", dir)
	}

	var paths []string
	err = filepath.WalkDir(dir, func(path string, entry fs.DirEntry, walkErr error) error {
		if walkErr != nil {
			return walkErr
		}
		if entry.Type().IsRegular() && strings.EqualFold(filepath.Ext(path), ".txt") {
			paths = append(paths, path)
		}
		return nil
	})
	return paths, err
}

// analyzeFiles распределяет файлы между фиксированным числом горутин.
func analyzeFiles(paths []string, workers int) []Result {
	jobs := make(chan string)
	results := make(chan Result)
	var wg sync.WaitGroup

	// Число обработчиков не превышает число файлов. Каждый получает задания из jobs.
	for i := 0; i < min(workers, len(paths)); i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for path := range jobs {
				stats, err := analyzeFile(path)
				results <- Result{Path: path, Stats: stats, Err: err}
			}
		}()
	}

	// Отдельная горутина отправляет задания, пока основная принимает результаты.
	go func() {
		for _, path := range paths {
			jobs <- path
		}
		close(jobs)
	}()

	// После завершения всех обработчиков новых результатов уже не будет.
	go func() {
		wg.Wait()
		close(results)
	}()

	// Общая коллекция принадлежит одной горутине, что исключает гонку при записи.
	var reports []Result
	for result := range results {
		reports = append(reports, result)
	}
	// Порядок завершения горутин произволен, поэтому сортируем по пути файла.
	sort.Slice(reports, func(i, j int) bool {
		return reports[i].Path < reports[j].Path
	})
	return reports
}

// run разбирает параметры, запускает анализ и возвращает код завершения программы.
// Потоки ввода-вывода передаются как интерфейсы io.Writer для удобства тестирования.
func run(args []string, stdout, stderr io.Writer) int {
	flags := flag.NewFlagSet("analyzer", flag.ContinueOnError)
	flags.SetOutput(stderr)
	dir := flags.String("dir", ".", "папка с текстовыми файлами")
	workers := flags.Int("workers", 4, "количество параллельных обработчиков")
	if err := flags.Parse(args); err != nil {
		if errors.Is(err, flag.ErrHelp) {
			return 0
		}
		return 2
	}
	if *workers < 1 || flags.NArg() != 0 {
		fmt.Fprintln(stderr, "Укажите положительное число обработчиков и параметры через флаги.")
		return 2
	}

	paths, err := findTextFiles(*dir)
	if err != nil {
		fmt.Fprintln(stderr, "Ошибка поиска файлов:", err)
		return 1
	}
	if len(paths) == 0 {
		fmt.Fprintln(stdout, "Файлы .txt не найдены.")
		return 0
	}

	fmt.Fprintf(stdout, "Найдено файлов: %d. Обработчиков: %d.\n", len(paths), min(*workers, len(paths)))
	fmt.Fprintf(stdout, "Папка: %s\n\n", *dir)
	writer := tabwriter.NewWriter(stdout, 0, 0, 3, ' ', 0)
	fmt.Fprintln(writer, "Файл\tСтроки\tСлова\tСимволы")

	var total Stats
	var successful int
	for _, result := range analyzeFiles(paths, *workers) {
		if result.Err != nil {
			fmt.Fprintf(stderr, "Ошибка файла %s: %v\n", result.Path, result.Err)
			continue
		}
		name, _ := filepath.Rel(*dir, result.Path)
		fmt.Fprintf(writer, "%s\t%d\t%d\t%d\n", name, result.Stats.Lines, result.Stats.Words, result.Stats.Chars)
		total.Lines += result.Stats.Lines
		total.Words += result.Stats.Words
		total.Chars += result.Stats.Chars
		successful++
	}
	fmt.Fprintf(writer, "Итого (%d)\t%d\t%d\t%d\n", successful, total.Lines, total.Words, total.Chars)
	if err := writer.Flush(); err != nil {
		fmt.Fprintln(stderr, "Ошибка вывода:", err)
		return 1
	}
	if successful != len(paths) {
		return 1
	}
	return 0
}

func main() {
	os.Exit(run(os.Args[1:], os.Stdout, os.Stderr))
}
