numbers = (1, 2, 3, 4, 5)
languages = {
	"c++", "css", "html", "java", "react", "python"
}
compilers = {"vs code" , "programiz" "qoder", "replit", "scrimba"}

print(numbers)
print(numbers[0])
print(numbers[0:1])

print(languages)
print(set(languages))
languages.add("SQL")
languages.remove("css")
languages.discard("python")
print(languages)

print(compilers)
print("union",compilers.union(languages))
print("difference",compilers.difference(languages))

print("intersection",compilers.intersection(languages))

print("symmetric difference",compilers.symmetric_difference(languages))


