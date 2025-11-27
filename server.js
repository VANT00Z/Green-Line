const express = require('express')

const app = express()
app.use(express.static('css'))

app.get('/', (req, res) => {
  res.sendFile(__dirname + '/index.html')
})

app.get('/ex-info', (req, res) => {
  res.sendFile(__dirname + '/html/доп-информация.html')
})

app.get('/delivery', (req, res) => {
  res.sendFile(__dirname + '/html/Доставка.html')
})

app.get('/contacts', (req, res) => {
  res.sendFile(__dirname + '/html/Контакты.html')
})

app.get('/statistics', (req, res) => {
  res.sendFile(__dirname + '/html/Статистика.html')
})


const PORT = 3000
const HOST = 'localhost'

app.listen(PORT, HOST, () => {
  console.log(`Сервер запущен. Адрес: http://${HOST}:${PORT}`)
})


// получение id из запроса
// app.get('/user/:username/:id', (req, res) => {
//   read.send(`id пользователя: ${req.params.username}`)
// })