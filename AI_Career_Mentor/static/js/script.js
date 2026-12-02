// AI Career Mentor JavaScript
// Confirm Logout
function confirmLogout() {
    return confirm("Are you sure you want to logout?");
}
// Resume Upload Success
function resumeUploaded() {
    alert("Resume uploaded successfully!");
}
// Interview Submitted
function interviewSubmitted() {
    alert("Interview submitted successfully!");
}
// Download Report
function downloadReport() {
    alert("PDF Report is downloading...");
}
// Page Loaded
window.onload = function () {
    console.log("AI Career Mentor Loaded Successfully");
};
function showLoader(){
    document.getElementById("loader").style.display="block";
}