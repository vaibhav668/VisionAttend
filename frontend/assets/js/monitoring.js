document.addEventListener("DOMContentLoaded", () => {

    console.log("Monitoring Page Loaded");

    // ==========================
    // Elements
    // ==========================

    const startCameraBtn = document.getElementById("startCameraBtn");
    const stopCameraBtn = document.getElementById("stopCameraBtn");

    const cameraStatus = document.getElementById("cameraStatus");
    const aiStatus = document.getElementById("aiStatus");

    const studentPhoto = document.getElementById("studentPhoto");
    const studentName = document.getElementById("studentName");
    const studentID = document.getElementById("studentID");
    const studentBranch = document.getElementById("studentBranch");
    const confidence = document.getElementById("confidence");
    const attendanceStatus = document.getElementById("attendanceStatus");

    const detectionTable = document.getElementById("detectionTable");

    let recognitionTimer = null;

    // Disable Stop button initially
    stopCameraBtn.disabled = true;

    // ==========================
    // Start Camera
    // ==========================

    startCameraBtn.addEventListener("click", () => {

        // Prevent multiple timers
        if (recognitionTimer) {
            clearTimeout(recognitionTimer);
        }

        cameraStatus.textContent = "🟢 Online";
        aiStatus.textContent = "🟢 Running";

        startCameraBtn.disabled = true;
        stopCameraBtn.disabled = false;

        alert("Camera started successfully.");

        // Simulate AI detection after 5 seconds
        recognitionTimer = setTimeout(() => {

            studentPhoto.src = "./assets/images/profile-img.png";

            studentName.textContent = "Priya Singh";
            studentID.textContent = "CSE002";
            studentBranch.textContent = "CSE";
            confidence.textContent = "97.1%";
            attendanceStatus.textContent = "Present";

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${new Date().toLocaleTimeString()}</td>
                <td>Priya Singh</td>
                <td>CSE002</td>
                <td>97.1%</td>
            `;

            detectionTable.prepend(row);

            // Recognition completed
            recognitionTimer = null;

        }, 5000);

    });

    // ==========================
    // Stop Camera
    // ==========================

    stopCameraBtn.addEventListener("click", () => {

        cameraStatus.textContent = "🔴 Offline";
        aiStatus.textContent = "⏸ Stopped";

        startCameraBtn.disabled = false;
        stopCameraBtn.disabled = true;

        // Cancel pending recognition
        if (recognitionTimer) {
            clearTimeout(recognitionTimer);
            recognitionTimer = null;
        }

        // Reset Recognition Card
        studentPhoto.src = "./assets/images/profile-img.png";
        studentName.textContent = "Rahul Sharma";
        studentID.textContent = "CSE001";
        studentBranch.textContent = "CSE";
        confidence.textContent = "98.4%";
        attendanceStatus.textContent = "Present";

        alert("Camera stopped.");

    });

});
