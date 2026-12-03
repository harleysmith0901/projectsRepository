function change(){
            let change = document.getElementById('change')
            change.textContent='It has now changed'
        }

function changeback(){
    let change = document.getElementById('change')
    change.textContent='Click to change'
}

function enter(){
    newimage=document.createElement('img')
    newimage.src='pine.png'
    newimage.id='idk'
    where=document.getElementById('image')
    where.appendChild(newimage)
    
}

function popup(){
    alert('This is a pop up')
}

function exit(){
    rid=document.getElementById('idk')
    rid.remove()
    

}
