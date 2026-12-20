package main

import (
	"bytes"
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"
)

// writeTestFile создаёт изолированный тестовый файл, удаляемый вместе с TempDir.
func writeTestFile(t *testing.T, dir, name, content string) string {
	t.Helper()
	path := filepath.Join(dir, name)
	if err := os.MkdirAll(filepath.Dir(path), 0755); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(path, []byte(content), 0644); err != nil {
		t.Fatal(err)
	}
	return path
}

func TestAnalyzeFile(t *testing.T) {
	cases := []struct {
		name    string
		content string
		want    Stats
	}{
		{"empty", "", Stats{0, 0, 0}},
		{"unicode", "Привет, мир!\nGo", Stats{2, 3, 15}},
		{"crlf", "a b\r\n\r\nc\n", Stats{3, 3, 9}},
		{"long line", strings.Repeat("a", 100000), Stats{1, 1, 100000}},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			path := writeTestFile(t, t.TempDir(), "text.txt", tc.content)
			got, err := analyzeFile(path)
			if err != nil || got != tc.want {
				t.Fatalf("got %+v, %v; want %+v", got, err, tc.want)
			}
		})
	}
}

func TestAnalyzeFileErrors(t *testing.T) {
	dir := t.TempDir()
	invalid := writeTestFile(t, dir, "invalid.txt", "\xff")
	for _, path := range []string{invalid, filepath.Join(dir, "missing.txt")} {
		if _, err := analyzeFile(path); err == nil {
			t.Errorf("ожидалась ошибка для %s", path)
		}
	}
}

func TestFindTextFiles(t *testing.T) {
	dir := t.TempDir()
	a := writeTestFile(t, dir, "a.txt", "a")
	b := writeTestFile(t, dir, "sub/b.TXT", "b")
	writeTestFile(t, dir, "ignore.md", "ignored")
	got, err := findTextFiles(dir)
	if err != nil || !reflect.DeepEqual(got, []string{a, b}) {
		t.Fatalf("got %v, %v; want %v", got, err, []string{a, b})
	}
	if _, err := findTextFiles(a); err == nil {
		t.Error("ожидалась ошибка для пути к файлу")
	}
}

func TestAnalyzeFiles(t *testing.T) {
	dir := t.TempDir()
	a := writeTestFile(t, dir, "a.txt", "one two")
	b := writeTestFile(t, dir, "b.txt", "three")
	missing := filepath.Join(dir, "missing.txt")
	paths := []string{missing, b, a}

	// Сравниваем последовательную и параллельную обработку одних данных.
	for _, workers := range []int{1, 2, 8} {
		got := analyzeFiles(paths, workers)
		if len(got) != 3 || got[0].Path != a || got[1].Path != b || got[2].Path != missing {
			t.Fatalf("workers=%d: неверный порядок или число результатов: %+v", workers, got)
		}
		if got[0].Err != nil || got[0].Stats != (Stats{1, 2, 7}) ||
			got[1].Err != nil || got[1].Stats != (Stats{1, 1, 5}) || got[2].Err == nil {
			t.Fatalf("workers=%d: неверные результаты: %+v", workers, got)
		}
	}
}

func TestRun(t *testing.T) {
	dir := t.TempDir()
	writeTestFile(t, dir, "a.txt", "one two\n")
	writeTestFile(t, dir, "b.txt", "three")
	var stdout, stderr bytes.Buffer
	code := run([]string{"-dir", dir, "-workers", "2"}, &stdout, &stderr)
	if code != 0 || stderr.Len() != 0 {
		t.Fatalf("code=%d, stderr=%s", code, stderr.String())
	}
	for _, line := range strings.Split(stdout.String(), "\n") {
		if strings.HasPrefix(line, "Итого") {
			if got := strings.Fields(line); !reflect.DeepEqual(got, []string{"Итого", "(2)", "2", "3", "13"}) {
				t.Fatalf("неверный итог: %s", line)
			}
			return
		}
	}
	t.Fatal("итог не найден")
}

func TestRunErrors(t *testing.T) {
	dir := t.TempDir()
	writeTestFile(t, dir, "ok.txt", "Go")
	writeTestFile(t, dir, "invalid.txt", "\xff")
	var stdout, stderr bytes.Buffer
	if code := run([]string{"-dir", dir}, &stdout, &stderr); code != 1 ||
		!strings.Contains(stdout.String(), "ok.txt") || !strings.Contains(stderr.String(), "invalid.txt") {
		t.Fatalf("code=%d; stdout=%s; stderr=%s", code, stdout.String(), stderr.String())
	}
	if code := run([]string{"-workers", "0"}, &stdout, &stderr); code != 2 {
		t.Errorf("неверный код для нулевого числа обработчиков: %d", code)
	}
	if code := run([]string{"-dir", filepath.Join(dir, "missing")}, &stdout, &stderr); code != 1 {
		t.Errorf("неверный код для отсутствующей папки: %d", code)
	}
}
