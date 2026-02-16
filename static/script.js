let button = document.getElementById("uploadBtn");
let fileInput = document.getElementById("fileInput");
let status = document.getElementById("status");

button.addEventListener("click", function() {

  if (fileInput.files.length === 0) {
    status.textContent = "Please select a file first.";
    return;
  }

  let file = fileInput.files[0];
  status.textContent = "Selected file: " + file.name;

});
