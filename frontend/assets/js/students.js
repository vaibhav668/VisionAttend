document.addEventListener("DOMContentLoaded", () => {

    console.log("Students Page Loaded");

    const searchInput = document.getElementById("searchStudent");
    const addStudentBtn = document.getElementById("addStudentBtn");

    const tableRows =
        document.querySelectorAll(".student-table tbody tr");

    // ==========================
    // SEARCH STUDENTS
    // ==========================

    searchInput.addEventListener("keyup", () => {

        const value =
            searchInput.value.toLowerCase();

        tableRows.forEach((row) => {

            const text =
                row.textContent.toLowerCase();

            row.style.display =
                text.includes(value)
                    ? ""
                    : "none";
        });
    });

    // ==========================
    // ADD STUDENT
    // ==========================

    addStudentBtn.addEventListener("click", () => {

        alert(
            "Add Student functionality will be connected with backend later."
        );

    });

    // ==========================
    // EDIT BUTTONS
    // ==========================

    const editButtons =
        document.querySelectorAll(".edit-btn");

    editButtons.forEach((button) => {

        button.addEventListener("click", () => {

            const row =
                button.closest("tr");

            const name =
                row.children[1].textContent;

            alert(
                `Edit Student: ${name}`
            );

        });

    });

    // ==========================
    // DELETE BUTTONS
    // ==========================

    const deleteButtons =
        document.querySelectorAll(".delete-btn");

    deleteButtons.forEach((button) => {

        button.addEventListener("click", () => {

            const row =
                button.closest("tr");

            const name =
                row.children[1].textContent;

            const confirmDelete =
                confirm(
                    `Delete ${name}?`
                );

            if (confirmDelete) {

                row.remove();

            }

        });

    });

});