async function getPokemon() {
    let res = await fetch("https://pokeapi.co/api/v2/pokemon/1");
    let data = await res.json();
    document.getElementById("poke").innerText = data.name;
}

getPokemon();
