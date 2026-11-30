// 1. Challenge Complete Karne Ka Code
function completeChallenge(button) {
  // Button ka text badal dein
  button.innerHTML = "Completed ✅";
  
  // Button ka color green kar dein
  button.style.backgroundColor = "#2e7d32";
  button.style.cursor = "default";
  button.disabled = true; // Dobara click na ho sake

  // Points barhane ka code
  let pointsElement = document.querySelector('.points-box h2');
  if(pointsElement) {
    let currentPoints = parseInt(pointsElement.innerText);
    let newPoints = currentPoints + 10; 
    pointsElement.innerText = newPoints;
  }
  
  alert("Shabash! Aapne 10 Green Points kamaye. 🌿");
}

// Login Ka Code
function loginUser() {
  // ID ke zariye email ki value nikalna
  let email = document.getElementById("emailInput").value;
  
  if(email === "") {
    alert("Meharbani karke apna Email darj karein!");
  } else {
    alert("Welcome back to EcoTrack! 🌱 Aapka account successfully login ho gaya.");
    window.location.href = "dashboard.html"; 
  }
}
  }
}

// 3. Aaj Ki Date Dikhane Ka Code
window.onload = function() {
  let dateElement = document.getElementById('current-date');
  if(dateElement) {
    let today = new Date();
    let options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    dateElement.innerText = "📅 " + today.toLocaleDateString('en-US', options);
  }
}