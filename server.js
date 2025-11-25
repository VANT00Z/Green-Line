const http = require('http')
const fs = require('fs')

let server = http.createServer((req, res) => {
  if (req.url == '/') {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('index.html').pipe(res)
  } else if (req.url == '/ex-info') {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('html/доп-информация.html').pipe(res)
  } else if (req.url == '/contacts') {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('html/Контакты.html').pipe(res) 
  } else if (req.url == '/delivery') {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('html/Доставка.html').pipe(res) 
  } else if (req.url == '/statistics') {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('html/Статистика.html').pipe(res) 
  } else {
    res.writeHead(404, { 'content-type': 'text/html; charset=utf-8' })
    fs.createReadStream('html/spase-page.html').pipe(res)
  }
})

const PORT = 3000
const HOST = 'localhost'

server.listen(PORT, HOST, () => {
  console.log(`Сервер запущен. Адрес: http://${HOST}:${PORT}`)
})