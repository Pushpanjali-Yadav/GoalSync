document.addEventListener("DOMContentLoaded", function () {
  const heatmap = document.querySelector(".heatmap"); // Select only one heatmap
  if (!heatmap) return; // Safety check if heatmap is missing

  const days = heatmap.querySelectorAll(".day");
  days.forEach(day => {
    day.addEventListener("click", () => {
      day.classList.toggle("filled");
      // Optional: Add AJAX call to update backend
    });
  });
});
