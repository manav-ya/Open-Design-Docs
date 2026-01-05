const { Client } = require('pg');

// *************************************************************************************************
// PLEASE REPLACE WITH YOUR DATABASE CONNECTION DETAILS
// *************************************************************************************************
const client = new Client({
  user: 'your_username',
  host: 'your_host',
  database: 'your_database',
  password: 'your_password',
  port: 5432, // or your port
});
// *************************************************************************************************

const createTableQuery = `
  CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
  );
`;

async function provisionDatabase() {
  try {
    await client.connect();
    console.log('Connected to the database!');

    console.log('Creating table "users"...');
    await client.query(createTableQuery);
    console.log('Table "users" created successfully (if it did not exist).');

  } catch (err) {
    console.error('Error provisioning the database:', err);
  } finally {
    await client.end();
    console.log('Disconnected from the database.');
  }
}

provisionDatabase();
