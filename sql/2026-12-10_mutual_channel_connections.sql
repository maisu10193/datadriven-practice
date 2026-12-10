-- Mutual Channel Connections | DataDriven daily | 2026-12-10 | SQLite
-- Asked in: Google
-- Q: Senders who posted in both '#engineering' and '#data-team'.

-- Check: distinct msg_id, sender_id, channels (6, no NULL)
-- Step 1: Only the 2 channels, distinct sender + channel
WITH t1 AS (SELECT DISTINCT sender_id, channel
            FROM chat_msgs
            WHERE channel = '#engineering' OR channel = '#data-team'),
-- Step 2: Count channels per sender, keep count = 2
     t2 AS (SELECT sender_id, COUNT(*) AS num
            FROM t1
            GROUP BY sender_id)
SELECT sender_id FROM t2 WHERE num = 2;

-- Learned:
-- - "In both" = DISTINCT first, then count = 2.
-- - Text in single quotes '...', double quotes are for column names.
-- - Shorter: WHERE channel IN (...) + HAVING COUNT(DISTINCT channel) = 2
