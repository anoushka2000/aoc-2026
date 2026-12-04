using DataFrames
using CSV 

df = CSV.read("input.txt", DataFrame; header=["col"])

@info "Part 1" prod(sort(combine(groupby(df, :col), nrow => :count), :count, rev=true).col[1:3])
@info "Part 2" prod(sort(combine(groupby(df, :col), nrow => :count), :count, rev=false).col[1:3])