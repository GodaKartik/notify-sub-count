# notify-sub-count
* Small script to be notified of my YT channel's sub count ata user sepcified frequency
* working: get a copy of the channel homepage with the public url -> find the subscriber count and pluck the value -> nudge a telegram bot to sent the subscriber count

## how to use
### create secrets in your github repo 
1. repo home page (top nav pane) - **Settings**
2. from left menu, expand **Secrets and variables**
3. select **Actions**
4. **New repository secret**
5. create *TOKEN_TG_BOT* (paste your bot token as the value), TG_CHAT_ID (paste your chat id as the value), CHANNEL_URL (paste your channel homepage url) and save all 3. if you want to use other names for the secrets, you need to make changes to the code accordingly in main.py. go down to see how to generate a new token for your TG bot, get chat id, etc
6. voila!! every 1h you get an update with your sub count.

### how to create a bot, get token and chat id
1. go to telegram and search for @BotFather
2. start the bot and send `/newbot`, type a name for the bot and a username (must end in `bot`, example*bot*, sample*bot*, etc)
3. once the name and username are ready, you will get a token starting with a 10 digit number followed by a string of characters of the format - `1234567890xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`
4. in the same message there is a t.me/xxx url to go your bot. go to your bot and click start bot or type "hello"
5. then go to `https://api.telegram.org/botYOUR_TOKEN/getUpdates`. replace YOUR_TOKEN with the token from the step 3
6. in the JSON response find chat id and copy your chat id
7. paste chat id and the bot token in your repo secrets
