async function getJoke() {
    let res = await fetch("https://api.chucknorris.io/jokes/random");
    let data = await res.json();
    console.log(data.value);
}

getJoke();
