const express = require("express");
const cors = require("cors");
const bodyParser = require("body-parser");
const twilio = require("twilio");

const app = express();
app.use(cors());
app.use(bodyParser.json());

// Replace with your Twilio credentials
const accountSid = '22';
const authToken = '22f';  
const client = twilio(accountSid, authToken);

app.post("/send-sms", (req, res) => {
    const { to, message } = req.body;

    client.messages
        .create({
            body: message,
            from: 'YOUR_TWILIO_PHONE_NUMBER',
            to: to
        })
        .then(message => res.send({ success: true, sid: message.sid }))
        .catch(err => res.status(500).send({ success: false, error: err.message }));
});

app.listen(3000, () => console.log("Server running on http://localhost:3000"));
