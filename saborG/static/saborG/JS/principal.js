function showInput(option) {
    const linkInput = document.getElementById('link-input');
   
    const dropArea = document.getElementById('drop-area');
    const fileElem = document.getElementById('fileElem');

    if (option === 'link') {
        linkInput.style.display = 'block';
        imageInput.style.display = 'none';
        dropArea.style.display = 'none';
        fileElem.value = '';
    } 
}