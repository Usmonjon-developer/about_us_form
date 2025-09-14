document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("contactForm");

  form.addEventListener("submit", (e) => {
    // Frontend validatsiya
    const phone = document.getElementById("phone_number").value;
    if (!/^[0-9]{9,11}$/.test(phone)) {
      e.preventDefault();
      alert("Telefon raqam noto‘g‘ri formatda!");
    }
  });
});