// 🌾 script.js — adds interactivity to Crop Finder

document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector("form");
  const input = document.querySelector("input[name='pincode']");
  const button = document.querySelector("button");

  // ✅ Smooth fade-in animation for the page
  document.body.style.opacity = 0;
  setTimeout(() => {
    document.body.style.transition = "opacity 1.2s";
    document.body.style.opacity = 1;
  }, 100);

  // ✅ Validate 6-digit Pincode before submitting
  if (form) {
    form.addEventListener("submit", function (event) {
      const pincode = input.value.trim();
      if (!/^\d{6}$/.test(pincode)) {
        event.preventDefault(); // stop form submission
        alert("⚠️ Please enter a valid 6-digit Pincode!");
        input.focus();
      }
    });
  }

  // ✅ Hover effect for button
  if (button) {
    button.addEventListener("mouseenter", function () {
      button.style.transform = "scale(1.1)";
      button.style.transition = "0.2s";
    });

    button.addEventListener("mouseleave", function () {
      button.style.transform = "scale(1)";
    });
  }
});
