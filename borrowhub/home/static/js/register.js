function validateForm() {

    let email = document.forms[0]["email"].value;
    let phone = document.forms[0]["Phonenumber"].value;
    let aadhar = document.forms[0]["Aadhaar"].value;

    let errorBox = document.getElementById("errorBox");

    errorBox.style.display = "none";
    errorBox.innerHTML = "";

    if (!email.includes("@")) {
        errorBox.style.display = "block";
        errorBox.innerHTML = "Enter valid email";
        return false;
    }

    if (phone.length != 10) {
        errorBox.style.display = "block";
        errorBox.innerHTML = "Phone must be 10 digits";
        return false;
    }

    if (aadhar.length != 12) {
        errorBox.style.display = "block";
        errorBox.innerHTML = "Aadhaar must be 12 digits";
        return false;
    }

    return true;
}
