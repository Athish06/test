const express = require('express');
const cors = require('cors');

const app = express();
const port = 3001; // You can change this to your desired port

app.use(express.json());
app.use(cors());

const routes = require('./app/routes');

app.use('/', routes);

app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});