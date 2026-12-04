function distance(a::Char, b::Char)
    waypoints = "roygbv"
    n = length(waypoints)
    a == b && return n
    idx_a = findfirst(a, waypoints)
    idx_b = findfirst(b, waypoints)
    return idx_b > idx_a ? idx_b - idx_a : (n - idx_a) + idx_b
end

function total_distance(path::String)
    total = distance('r', path[1])
    for idx in 1:length(path)-1
        total += distance(path[idx], path[idx + 1])
    end
    return total
end

function rearrange(path::String)
    path_list = collect(path)
    new_path = "r"
    total = 0
    while length(path_list)>0
        distances = distance.(last(new_path), path_list)
        argmx = argmax(distances)
        total += maximum(distances)
        new_path *= string(popat!(path_list, argmx))
    end
    return new_path, total
end

println(total_distance("obbvb"))
println(total_distance("roygbv"))
println(total_distance("vbgyor"))
println(total_distance("vvvvvv"))
println("="^ 12)
content = read("input.txt", String)
@info total_distance(content)
println("="^ 12)
println(rearrange("vrvbvg"))
println(rearrange("groovyyoyo"))
println(rearrange("roygbvroygbvroygbv"))
println("="^ 12)
@info rearrange(content)
print("="^12)