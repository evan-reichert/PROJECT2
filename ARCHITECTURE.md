## $\color{violet}{\text{Architecture}}$
---
- Messages exchanged will start with the file path from the client, and the desired directory for saving the file
- If the file path doesn't exist, error handling will ask them to try again
- Error handling also handles invalid file paths
- If it does, the server will locate the file and send it to the client
- Once received by the client, it will save the file locally to the desired save point