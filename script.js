console.log("Script connected successfully!"); 
// Show user message
const userMsg = userTemplate.content.cloneNode(true);
const userElem = userMsg.querySelector('.message');
userMsg.querySelector('.text-content').textContent = question;
messagesContainer.appendChild(userMsg);

// scroll user message into view
userElem.scrollIntoView({ behavior: 'smooth', block: 'end' });

// Clear input
messageInput.value = '';
sendBtn.disabled = true;

// Call Flask API
try {
    const response = await fetch('/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ question })
    });

    const data = await response.text();
    
    // Show bot message
    const botMsg = botTemplate.content.cloneNode(true);
    const botElem = botMsg.querySelector('.message');
    botMsg.querySelector('.text-content').innerHTML = data;
    messagesContainer.appendChild(botMsg);

    // scroll bot message into view
    botElem.scrollIntoView({ behavior: 'smooth', block: 'end' });

} catch (err) {
    console.error(err);
}