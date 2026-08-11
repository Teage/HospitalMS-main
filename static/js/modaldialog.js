function openPatientDialog() {
  document.getElementById("modalbox").style.display = "block";
}

function closePatientDialog() {
  document.getElementById("modalbox").style.display = "none";
}

// function openDoctorDialog() {
//   fetch("/add_doctor")
//     .then((response) => response.text())
//     .then((html) => {
//       document.getElementById("add-doctor-btn").innerHTML = html;
//       document.getElementById("modalcontent").style.display = "block";
//     })
//     .catch((error) => {
//       console.error("Error fetching the doctor form:", error);
//     });
// }

// function closeDialog() {
//   document.getElementById("modalbox").style.display = "none";
// }

// function openDialogbox(url, title) {
//   fetch(url)
//     .then((response) => response.text())
//     .then((html) => {
//       document.getElementById("modalbox").style.display = "block";
//       document.getElementById("modal-content").innerHTML = html;
//       document.getElementById("modal-title").textContent = title;
//     })
//     .catch((error) => {
//       console.error("Error fetching the form:", error);
//     });
// }

// document.addEventListener("click", function (event) {
//   const button = event.target.closest(".open-modal");

//   if (!button) return;

//   const url = button.dataset.url;
//   const title = button.dataset.title;

//   openDialogbox(url, title);
// });

//Function to handle all dialogs event
// document.addEventListener("click", function (event) {
//   if (event.target.classList.contains("open-modal")) {
//     const url = event.target.getAttribute("data-url");
//     const title = event.target.getAttribute("data-title");

//     openDialogbox(url, title);
//   }
// });

function openDoctorDialog(url) {
  fetch(url)
    .then((response) => response.text())
    .then((html) => {
      document.getElementById("modal-body").innerHTML = html;
      document.getElementById("modalbox").style.display = "block";
    });
}

document.getElementById("closeModal").addEventListener("click", function () {
  document.getElementById("modalbox").style.display = "none";
});

document.addEventListener("click", function (event) {
  if (event.target.id === "add-doctor-btn") {
    const url = event.target.dataset.url;
    event.preventDefault();
    openDoctorDialog(url);
  }
  // if (event.target.id === "btn-add-teacher") {
  //   openDoctorDialog(url);
  // }
  // if (event.target.classList.contains("edit-student")) {
  //   const url = event.target.getAttribute("href");
  //   event.preventDefault();
  //   openDoctorDialog(url);
  // }

  // if (event.target.classList.contains("edit-teacher")) {
  //   const url = event.target.getAttribute("href");
  //   event.preventDefault();
  //   openDoctorDialog(url);
  // }
});
