document.querySelector('#cambiar_contra').addEventListener('submit',function(event){


    const contra = document.getElementById('new-password').value;
    const confi_contra = document.getElementById('confirm-password').value;

    if( contra != confi_contra){

        event.preventDefault();
        alert('La contraseña no considen');
        document.getElementById('new-password').value = '';
        document.getElementById('vconfirm-password').value ='';
    }


})