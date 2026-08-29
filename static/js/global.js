function showAddDepartmentForm() {
  const url = document.getElementById("add_dept_btn").dataset.url; // Get the URL from the data-url attribute
  fetch(url)
    .then((response) => {
      if (!response.ok) {
        throw new Error("HTTP error! Status: " + response.status);
      }
      return response.text();
    })
    .then((html) => {
      document.getElementById("add_dept").innerHTML = html;
    })
    .catch((error) => {
      console.error("Error fetching the form:", error);
    });
}

document
  .getElementById("add_dept_btn")
  .addEventListener("click", showAddDepartmentForm);

//function to call all forms button in admin2.html
function loadForm_btns(url, targetId) {
  fetch(url)
    .then((response) => {
      if (!response.ok) {
        throw new Error("HTTP error! Status: " + response.status);
      }
      return response.text();
    })
    .then((html) => {
      document.getElementById(targetId).innerHTML = html;
    })
    .catch((error) => {
      console.error("Error fetching the form:", error);
    });
}

document.addEventListener("click", function (event) {
  const button = event.target.closest(".load-form-btn");

  if (!button) return;

  const url = button.dataset.url;
  const targetId = button.dataset.target;

  loadForm_btns(url, targetId);
});
