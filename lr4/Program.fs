let tupleFunctionTupled (a: int, b: float, c: string) =
    (a * 2, b + 10.5, c.ToUpper())

let tupleFunctionCurried (a: int) (b: float) (c: string) =
    (a * 2, b + 10.5, c.ToUpper())

let rec sumRange (a: int) (b: int) : int =
    if a > b then 0
    else a + sumRange (a + 1) b

let sumRangeTail (a: int) (b: int) : int =
    let rec loop current acc =
        if current > b then acc
        else loop (current + 1) (acc + current)
    loop a 0

let rec State1 (x: int) =
    printfn $"1: x = %d{x} -> (+1) %d{x + 1}"
    let x_next = x + 1
    if x_next > 3 then State2 x_next
    else State1 x_next
and State2 (x: int) =
    printfn $"2: x = %d{x} -> (^2) %d{x * x}"
    let x_next = x + 1
    if x_next > 6 then State3 x_next
    else State2 x_next
and State3 (x: int) =
    printfn $"3: x = %d{x} -> (^3) %d{x * x * x}"
    let x_next = x + 1
    if x_next <= 10 then State3 x_next

let sumWithLambdaTuple (a: int, b: int, c: int, f: int -> int -> int -> int) : int =
    f a b c

let sumWithLambdaCurried (a: int) (b: int) (c: int) (f: int -> int -> int -> int) : int =
    f a b c

let makeGenericTuple a b c =
    (a, b, c)

let makeTypedTuple a b c =
    let _ = a + 0
    let _ = b + 0.0 
    let _ = c + ""
    (a, b, c)

let sumGeneric (a, b, c, sumFunc) =
    sumFunc (a, b, c)

let sumInt (a, b, c) =
    sumGeneric (a, b, c, fun (x, y, z) -> x + y + z)

let sumFloat (a, b, c) =
    sumGeneric (a, b, c, fun (x, y, z) -> x + y + z + 0.0)

let sumString (a, b, c) =
    sumGeneric (a, b, c, fun (x, y, z) -> x + y + z + "")

let getEvenPowers () =
    [ for x in 1 .. 10 do
        if x % 2 = 0 then
            yield (x, x * x, x * x * x) ]

let rec squareListIf (lst: int list) : int list =
    if lst.IsEmpty then []
    else (lst.Head * lst.Head) :: squareListIf lst.Tail

let rec squareListMatchHeadTail : int list -> int list = function
    | lst when lst.IsEmpty -> []
    | lst -> (lst.Head * lst.Head) :: squareListMatchHeadTail lst.Tail

let sampleList = [ 5; -2; 10; 3; -8; 7; 1; -4; 6; 2 ]

let task10_comb1 lst =
    List.sum (List.sort (List.map (fun x -> x * 2) (List.filter (fun x -> x > 0) lst)))

let task10_comb2 lst =
    List.fold (fun acc x -> acc + x) 0 (List.sort (List.map (fun x -> x * 2) (List.filter (fun x -> x > 0) lst)))

let task10_comb3 lst =
    let positiveSorted = List.sort (List.filter (fun x -> x > 0) lst)
    let squared = List.map (fun x -> x * x) positiveSorted
    List.zip positiveSorted squared

let task11_comb1 lst =
    lst
    |> List.filter (fun x -> x > 0)
    |> List.map (fun x -> x * 2)
    |> List.sort
    |> List.sum

let task11_comb2 lst =
    lst
    |> List.filter (fun x -> x > 0)
    |> List.map (fun x -> x * 2)
    |> List.sort
    |> List.fold (fun acc x -> acc + x) 0

let task11_comb3 lst =
    lst
    |> List.filter (fun x -> x > 0)
    |> List.sort
    |> fun filtered -> List.zip filtered (filtered |> List.map (fun x -> x * x))

let pipelineComb1 =
    List.filter (fun x -> x > 0)
    >> List.map (fun x -> x * 2)
    >> List.sort
    >> List.sum

let pipelineComb2 =
    List.filter (fun x -> x > 0)
    >> List.map (fun x -> x * 2)
    >> List.sort
    >> List.fold (fun acc x -> acc + x) 0

let prepareFilteredSorted =
    List.filter (fun x -> x > 0)
    >> List.sort

let task12_comb3 lst =
    let baseList = prepareFilteredSorted lst
    let squarePipeline = List.map (fun x -> x * x)
    List.zip baseList (squarePipeline baseList)


[<EntryPoint>]
let main argv =
    printfn "Задание 1"
    let tRes1 = tupleFunctionTupled (10, 3.14, "fsharp")
    let tRes2 = tupleFunctionCurried 10 3.14 "fsharp"
    printfn $"tupleFunctionTupled (10, 3.14, \"fsharp\") = %A{tRes1}"
    printfn $"tupleFunctionCurried 10 3.14 \"fsharp\" = %A{tRes2}"

    printfn "\nЗадание 2"
    let recSum = sumRange 1 10
    printfn $"sumRange 1 10 = %d{recSum}"

    printfn "\nЗадание 3"
    let tailSum = sumRangeTail 1 10
    printfn $"sumRangeTail 1 10 = %d{tailSum}"

    printfn "\nЗадание 4"
    printfn "Запуск конечного автомата со State1(1):"
    State1 1

    printfn "\nЗадание 5"
    let lambdaSum1 = sumWithLambdaTuple (5, 15, 25, fun x y z -> x + y + z)
    let lambdaSum2 = sumWithLambdaCurried 5 15 25 (fun x y z -> x + y + z)
    printfn $"sumWithLambdaTuple (5, 15, 25, fun x y z -> x + y + z) = %d{lambdaSum1}"
    printfn $"sumWithLambdaCurried 5 15 25 (fun x y z -> x + y + z) = %d{lambdaSum2}"

    printfn "\nЗадание 6"
    let gen1 = makeGenericTuple true 'A' [ 1; 2; 3 ]
    let typed1 = makeTypedTuple 42 3.14159 "Hello F#"
    printfn $"makeGenericTuple true 'A' [1; 2; 3] = %A{gen1}"
    printfn $"makeTypedTuple 42 3.14159 \"Hello F#\" = %A{typed1}"

    printfn "\nЗадание 7"
    let intSumRes = sumInt (10, 20, 30)
    let floatSumRes = sumFloat (1.5, 2.5, 3.5)
    let stringSumRes = sumString ("Функциональное ", "программирование ", "F#")
    printfn $"sumInt (10, 20, 30) = %d{intSumRes}"
    printfn $"sumFloat (1.5, 2.5, 3.5) = %f{floatSumRes}"
    printfn $"sumString (\"Функциональное \", \"программирование \", \"F#\") = \"%s{stringSumRes}\""

    printfn "\nЗадание 8"
    let powers = getEvenPowers ()
    for (num, sq, cb) in powers do
        printfn $"%2d{num}, %3d{sq}, %4d{cb}"

    printfn "\nЗадание 9"
    let originalList = [ 1 .. 6 ]
    let sqIf = squareListIf originalList
    let sqHeadTail = squareListMatchHeadTail originalList
    printfn $"Исходный список: %A{originalList}"
    printfn $"squareListIf: %A{sqIf}"
    printfn $"squareListMatchHeadTail: %A{sqHeadTail}"

    printfn "\nЗадания 10, 11, 12"
    printfn $"Исходный список: %A{sampleList}"

    printfn "\nЗадание 10"
    let r10_1 = task10_comb1 sampleList
    let r10_2 = task10_comb2 sampleList
    let r10_3 = task10_comb3 sampleList
    printfn $"filter > 0 -> map (*2) -> sort -> sum: %d{r10_1}"
    printfn $"filter > 0 -> map (*2) -> sort -> fold: %d{r10_2}"
    printfn $"filter > 0 -> sort -> zip с квадратами: %A{r10_3}"

    printfn "\nЗадание 11"
    let r11_1 = task11_comb1 sampleList
    let r11_2 = task11_comb2 sampleList
    let r11_3 = task11_comb3 sampleList
    printfn $"|> с List.sum: %d{r11_1}"
    printfn $"|> со List.fold: %d{r11_2}"
    printfn $"|> с List.zip: %A{r11_3}"

    printfn "\nЗадание 12:"
    let r12_1 = pipelineComb1 sampleList
    let r12_2 = pipelineComb2 sampleList
    let r12_3 = task12_comb3 sampleList
    printfn $">> с List.sum: %d{r12_1}"
    printfn $">> с List.fold: %d{r12_2}"
    printfn $">> с List.zip): %A{r12_3}"

    0
