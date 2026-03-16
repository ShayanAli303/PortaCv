
const menuToggle = document.getElementById("menu-toggle");
const navLinks = document.getElementById("nav-links");

menuToggle.addEventListener("click", () => {
  navLinks.classList.toggle("active");
});
document.addEventListener("click", function (e) {
  if (e.target.closest(".add-btn")) {
    const inputGroup = e.target.closest(".input-group");
    const container = inputGroup.parentElement; 

    // create a new wrapper for the new input
    const newGroup = document.createElement("div");
    newGroup.classList.add("input-group");

    // create the new input
    const newInput = document.createElement("input");
    newInput.type = inputGroup.querySelector("input").type;
    newInput.placeholder = "Enter more...";

    // create the plus button again
    const newBtn = document.createElement("button");
    newBtn.type = "button";
    newBtn.classList.add("add-btn");
    newBtn.innerHTML = '<i class="fas fa-plus"></i>';

    // append input + button to wrapper
    newGroup.appendChild(newInput);
    newGroup.appendChild(newBtn);

    // append wrapper to container
    container.appendChild(newGroup);
  }
});
