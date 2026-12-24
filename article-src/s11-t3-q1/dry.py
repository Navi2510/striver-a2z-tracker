from dryhelp import step, arr
o = [step(vars={"time": 1, "tweets[1]": "[(1, 5)]"}, check="postTweet(1, 5)", en="Store with a timestamp.", hi="Timestamp ke saath store.", title="post"),
     step(vars={"feed(1)": "[5]"}, check="heap {(1, 5)} → pop 5", en="Only user 1.", hi="Sirf user 1.", title="feed"),
     step(vars={"follows[1]": "{2}"}, check="follow(1, 2)", en="Add to the set.", hi="Set me add.", title="follow"),
     step(vars={"time": 2, "tweets[2]": "[(2, 6)]"}, check="postTweet(2, 6)", en="Timestamp 2.", hi="Timestamp 2.", title="post"),
     step(arrays=[arr(["(2,6)", "(1,5)"], "max-heap by time", hl=[0])], check="pop (2,6) → 6, pop (1,5) → 5", en="Newest first.", hi="Naya pehle.", title="feed"),
     step(vars={"follows[1]": "{}", "feed(1)": "[5]"}, check="unfollow(1, 2)", en="Back to own tweets.", hi="Wapas sirf apne.", title="unfollow"),
     step(vars={"outputs": "[5], [6, 5], [5]"}, final=True, en="Matches.", hi="Match.")]
b = [step(arrays=[arr(["(1,5)", "(2,6)"], "all tweets", hl=[1, 0])], check="scan from the end: 6 by user 2 (followed) ✓, 5 by user 1 ✓", en="Filter while scanning.", hi="Scan karte filter.", title="feed after follow"),
     step(vars={"outputs": "[5], [6, 5], [5]"}, final=True, en="Same answers, more scanning.", hi="Same answers, zyada scan.")]
DRY = {"brute": {"input": "post(1,5), feed(1), follow(1,2), post(2,6), feed(1), unfollow(1,2), feed(1)", "steps": b}, "optimal": {"input": "post(1,5), feed(1), follow(1,2), post(2,6), feed(1), unfollow(1,2), feed(1)", "steps": o}}
