let data = [];
loadData();
function loadData(){
    fetch("/get")
    .then(function(response){
        return response.json();
    })
    .then(function(result){
        data = result;
        showData(data);
    });
}
function showData(list){
    let table = document.getElementById("tableBody");
    table.innerHTML = "";
    for(let i=0;i<list.length;i++){
        table.innerHTML +=
        "<tr>" +
        "<td>"+list[i].id+"</td>" +
        "<td>"+list[i].pole+"</td>" +
        "<td>"+list[i].ward+"</td>" +
        "<td>"+list[i].street+"</td>" +
        "<td>"+list[i].fault+"</td>" +
        "<td>"+list[i].status+"</td>" +
        "<td><button onclick='editData("+i+")'>Edit</button></td>" +
        "</tr>";
    }
    document.getElementById("count").innerHTML = "Total Records : " + list.length;
}
function searchData(){
    let text = document.getElementById("search").value.toLowerCase();
    let result = [];
    for(let i=0;i<data.length;i++){
        if(data[i].street.toLowerCase().includes(text)){
            result.push(data[i]);
        }
    }
    showData(result);

}
function filterData(){
    let value = document.getElementById("filter").value;
    if(value=="All"){
        showData(data);
        return;
    }
    let result = [];
    for(let i=0;i<data.length;i++){
        if(data[i].status==value){
            result.push(data[i]);
        }
    }
    showData(result);
}
function addData(){
    let pole = document.getElementById("pole").value;
    let ward = document.getElementById("ward").value;
    let street = document.getElementById("street").value;
    let fault = document.getElementById("fault").value;
    let status = document.getElementById("status").value;
    if(pole=="" || ward=="" || street=="" || fault==""){
        alert("Please fill all fields");
        return;
    }
    fetch("/add",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"

        },
        body:JSON.stringify({
            pole:pole,
            ward:ward,
            street:street,
            fault:fault,
            status:status
        })
    })
    .then(function(response){
        return response.json();
    })
    .then(function(result){
        alert(result.message);
        loadData();
        clearForm();
    });
}
function editData(index){
    document.getElementById("id").value = data[index].id;
    document.getElementById("pole").value = data[index].pole;
    document.getElementById("ward").value = data[index].ward;
    document.getElementById("street").value = data[index].street;
    document.getElementById("fault").value = data[index].fault;
    document.getElementById("status").value = data[index].status;
}
function updateData(){
    let id = document.getElementById("id").value;
    let pole = document.getElementById("pole").value;
    let ward = document.getElementById("ward").value;
    let street = document.getElementById("street").value;
    let fault = document.getElementById("fault").value;
    let status = document.getElementById("status").value;
    if(id==""){
        alert("Select a record to update");
        return;
    }
    fetch("/update",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            id:id,
            pole:pole,
            ward:ward,
            street:street,
            fault:fault,
            status:status
        })
    })
    .then(function(response){
        return response.json();
    })
    .then(function(result){
        alert(result.message);
        loadData();
        clearForm();
    });
}
function clearForm(){
    document.getElementById("id").value = "";
    document.getElementById("pole").value = "";
    document.getElementById("ward").value = "";
    document.getElementById("street").value = "";
    document.getElementById("fault").value = "";
    document.getElementById("status").value = "Pending";
}