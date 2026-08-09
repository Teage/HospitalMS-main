function showSection(sectionId) {
  // Hide all sections
  const sections = document.querySelectorAll(".content-section");
  sections.forEach((section) => {
    section.style.display = "none";
  });

  // Show selected section
  document.getElementById(sectionId).style.display = "block";

  // Update sidebar active link
  const links = document.querySelectorAll(".sidebar a");
  links.forEach((link) => {
    link.classList.remove("active");
  });
  event.target.classList.add("active");
}

// function logout() {
//   if (confirm("Are you sure you want to logout?")) {
//     window.location.href = "/logout";
//   }
// }

function fetchAppointmentForm() {
  fetch("/get_appointment_form")
    .then((response) => response.text())
    .then((html) => {
      document.getElementById("view-appointment-form").innerHTML = html;
    })
    .catch((error) => {
      console.error("Error fetching appointment form:", error);
    });
}

document.addEventListener("DOMContentLoaded", () => {
  // Fetch the appointment form when the page loads
  fetchAppointmentForm();
});
