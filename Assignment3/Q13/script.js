function checkNumber(num) {
    return new Promise((resolve, reject) => {
        num > 10 ? resolve("Success") : reject("Failed");
    });
}

checkNumber(15).then(console.log).catch(console.log);
