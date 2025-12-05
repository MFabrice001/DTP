let names = ["John", "Mary", "Keza", "Fabrice"];

names.forEach(n => {
    let li = document.createElement("li");
    li.textContent = n;
    document.getElementById("list").appendChild(li);
});
