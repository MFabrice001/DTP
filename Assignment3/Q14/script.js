function addTodo() {
    let text = document.getElementById("todoInput").value;
    let li = document.createElement("li");
    li.textContent = text;
    document.getElementById("todoList").appendChild(li);
}
