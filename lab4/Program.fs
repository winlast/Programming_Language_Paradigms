// 1. Передача параметров кортежем и каррирование.
let pairTuple (x, y) = (x, y)
let pairCurried x y = (x, y)

// 2-3. Обычная и хвостовая рекурсия.
let rec sumRange first last =
    if first > last then 0
    else first + sumRange (first + 1) last

let sumRangeTail first last =
    let rec loop current total =
        if current > last then total
        else loop (current + 1) (total + current)
    loop first 0

// 4. Светофор: красный -> зелёный -> жёлтый -> красный.
let rec red steps =
    printfn "Красный"
    if steps > 1 then green (steps - 1)
and green steps =
    printfn "Зелёный"
    if steps > 1 then yellow (steps - 1)
and yellow steps =
    printfn "Жёлтый"
    if steps > 1 then red (steps - 1)

// 5. Передача функции суммирования.
let applyTuple (a: int, b: int, c: int, combine) = combine a b c
let applyCurried (a: int) (b: int) (c: int) combine = combine a b c

// 6. Обобщённые параметры и вывод конкретных типов из тела.
let triple a b c = (a, b, c)
let typedTriple a b c = (a + 1, b + 0.5, c + "!")

// 7. Сначала задаём операцию, затем фиксируем типы аргументов.
let addThree add a b c = add (add a b) c
let addInts a b c = addThree (+) a b (c: int)
let addFloats a b c = addThree (+) a b (c: float)
let addStrings a b c = addThree (+) a b (c: string)

// 8-9. Генератор списка и рекурсивный обход.
let powers = [for n in 1..10 do if n % 2 = 0 then yield (n, n * n, n * n * n)]
let square n = n * n

let rec squaresIf (values: int list) =
    if values.IsEmpty then []
    else square values.Head :: squaresIf values.Tail

let rec squaresMatch = function
    | [] -> []
    | values -> square values.Head :: squaresMatch values.Tail

// 10-12. Три одинаковые комбинации в трёх формах записи.
let isEven n = n % 2 = 0
let transform values = List.map square (List.sort (List.filter isEven values))

let combinations values =
    let squares = transform values
    (List.sum squares, List.fold (+) 0 squares, List.zip (List.sort (List.filter isEven values)) squares)

let transformPipe values =
    values |> List.filter isEven |> List.sort |> List.map square

let combinationsPipe values =
    let squares = values |> transformPipe
    let total = squares |> List.sum
    let folded = squares |> List.fold (+) 0
    let pairs = squares |> List.zip (values |> List.filter isEven |> List.sort)
    (total, folded, pairs)

let evensSorted = List.filter isEven >> List.sort
let transformComposition = evensSorted >> List.map square

let combinationsComposition values =
    let sum = transformComposition >> List.sum
    let fold = transformComposition >> List.fold (+) 0
    let pairs = transformComposition >> List.zip (evensSorted values)
    (sum values, fold values, pairs values)

[<EntryPoint>]
let main _ =
    printfn "1. Кортежи: %A и %A" (pairTuple (2, 3)) (pairCurried 2 3)
    printfn "2. Рекурсия: %d" (sumRange 1 5)
    printfn "3. Хвостовая рекурсия: %d" (sumRangeTail 1 5)
    printfn "4. Конечный автомат:"
    red 4
    printfn "5. Лямбда: %d и %d"
        (applyTuple (1, 2, 3, fun a b c -> a + b + c))
        (applyCurried 1 2 3 (fun a b c -> a + b + c))
    printfn "6. Кортежи: %A и %A" (triple true "F#" 7) (typedTriple 2 1.5 "Python")
    printfn "7. Сложение: %d, %g, %s" (addInts 1 2 3) (addFloats 1.5 2.5 3.5) (addStrings "а" "б" "в")
    printfn "8. Степени чётных чисел: %A" powers
    let values = [5; 2; 4; 1; 0; 3]
    printfn "9. Квадраты: %A и %A" (squaresIf values) (squaresMatch values)
    printfn "10. Вызовы функций: %A" (combinations values)
    printfn "11. Поток: %A" (combinationsPipe values)
    printfn "12. Композиция: %A" (combinationsComposition values)
    0
