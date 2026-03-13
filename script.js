function searchInternships() {

let input = document.querySelector("input").value.toLowerCase();

let cards = document.querySelectorAll(".card");

cards.forEach(card => {

let title = card.innerText.toLowerCase();

if (title.includes(input)) {
card.style.display = "block";
} 
else {
card.style.display = "none";
}

});

}


document.querySelectorAll(".card button").forEach(btn => {

btn.onclick = function() {
alert("Application Submitted Successfully!");
}

});


