
const express = require('express');
const app = express();
app.use(express.json());

app.post('/event', (req,res)=>{
    console.log("Received event:", req.body);
    res.json({status:"forwarded"});
});

app.listen(4000, ()=> console.log("Node ingestion running"));
