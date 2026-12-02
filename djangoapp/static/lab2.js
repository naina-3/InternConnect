// Handle form submit event
document.getElementById("applicationForm").addEventListener("submit", function(event) {

    // Stop form from refreshing the page
    event.preventDefault();

    // Read values entered by the user
    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;

    // Validate user input
    if (name == "" || email == "") {

        alert("Please enter your name and email.");

    } else {

        // Display success message
        alert("Application submitted successfully! Thank you, " + name);

    }

});

