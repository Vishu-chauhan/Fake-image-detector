function previewImage(event) {
    const imagePreview = document.getElementById('imagePreview');
    const file = event.target.files[0];
  
    if (file) {
      const reader = new FileReader();
  
      reader.onload = function(e) {
        imagePreview.src = e.target.result;
        imagePreview.style.display = 'block'; // Make the preview visible
      }
  
      reader.readAsDataURL(file); // Read the file as a data URL
    } else {
      imagePreview.src = '#'; // Clear the preview
      imagePreview.style.display = 'none'; // Hide the preview if no file is selected
    }
  }
  
  async function analyzeImage() {
    let fileInput = document.getElementById("imageInput");
    let file = fileInput.files[0];
  
    if (!file) {
      alert("❌ Please select an image!");
      return;
    }
  
    let formData = new FormData();
    formData.append("image", file);
  
    try {
      console.log("🚀 Sending request to FastAPI...");
  
      let response = await fetch("http://127.0.0.1:8000/analyze/",  {
        method: "POST",
        body: formData,
        headers: {
          "Accept": "application/json"
        }
      });
  
      if (!response.ok) {
        throw new Error("Server Error: " + response.statusText);
      }
  
      let data = await response.json();
      localStorage.setItem("status", data.status);
      window.location.href = "result.html";
  
    } catch (error) {
      console.error("❌ Fetch Error:", error);
      alert("❌ Error analyzing image: " + error.message);
    }
  }