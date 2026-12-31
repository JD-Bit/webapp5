"""2027 letters. This is the only file you edit for words, songs, photos, and dates.

Each envelope stays sealed until its `unlock` time, in its own `timezone`.
The check runs on the server. `title`, `body`, `song`, and `photos` are not
sent to the browser before that moment, and not until the envelope is opened.

Times are local, 24-hour ISO. "2027-01-01T00:00:00" is the first moment of
that day. Leave `song` as "" and `photos` as [] to hide them.

    song: a Spotify or YouTube link, for example
        "https://open.spotify.com/track/..."
        "https://www.youtube.com/watch?v=..."
    photos: paths from the project folder, for example
        ["assets/letters/june.jpg"]

`timezone` is any IANA name. The default is Asia/Singapore.
January is already open. There is no midnight lock on that envelope.
Its card still says Since 1 Jan 2027, from the optional `since` date.
February through December stay on Asia/Singapore.

The page itself is already open. `page_unlock` in `page_timezone` is
31 Dec 2026, 00:00 Asia/Seoul, so 2027 is the default year now.
Change those two lines to move the reveal. Older years stay in the sidebar.

`heart` is the year mark (sidebar icon and the page). `accent` is the ivory
used on seals and rules. Placeholder heart: 🤍

Korea pictures are not listed here. Drop them in assets/korea/ and, if you
want captions, edit assets/korea/captions.toml.

Preview, only with the key in .streamlit/secrets.toml (see the example there):

    ?preview=2027-02-14&key=YOUR_KEY
    ?preview=2027-02-14T21:30&key=YOUR_KEY
    ?preview=2026-12-30T22:59&key=YOUR_KEY
    ?preview=2026-12-31&key=YOUR_KEY

The preview clock is `preview_timezone` (Asia/Singapore). The "Previewing …"
line names that zone. The page appears on `page_timezone`. A date alone means
00:00 that morning in Singapore. `?preview=2026-12-30` is still the old site.
`?preview=2026-12-31` shows the 2027 page with January ready and February
sealed. `?preview=2027-01-01` is the same: January is open and February
stays sealed. Without the matching key, preview does nothing.

The dates below are checked by tests/test_letters_lock.py. If you move an
unlock, update that test too. Months that still say PLACEHOLDER are waiting
for their real letter. January is already written.
"""

from __future__ import annotations


def letter(
    *,
    id: str,
    month: str,
    label: str,
    unlock: str,
    title: str,
    body: str,
    timezone: str = "Asia/Singapore",
    song: str = "",
    photos: list | None = None,
    since: str = "",
) -> dict:
    """One envelope. Edit the arguments; you don't need to touch the page code."""
    return {
        "id": id,
        "month": month,
        "label": label,
        "unlock": unlock,
        "timezone": timezone,
        "title": title,
        "body": body,
        "song": song,
        "photos": [] if photos is None else list(photos),
        # Shown on the card after it opens. Leave "" to use the unlock date.
        "since": since,
    }


SETTINGS = {
    "heart": "🤍",
    "accent": "#f4efe6",
    # Sidebar icon and the mark under the headline. One place to change the year.
    "headline": "Letters for the year ahead",
    # Picture above the headline. Leave "" to hide it.
    "header_image": "assets/happy-new-year.jpg",
    # January's letter is the welcome, so this line stays empty.
    "intro": "",
    # First moment the 2027 page appears and becomes the default year.
    # Already open on 31 Dec 2026. January has no midnight lock.
    "page_unlock": "2026-12-31T00:00:00",
    "page_timezone": "Asia/Seoul",
    "default_timezone": "Asia/Singapore",
    # ?preview= is read in this zone, and the banner names it. Singapore,
    # so a date is midnight there, where February–December open.
    "preview_timezone": "Asia/Singapore",
    "reveal_prompt": "click only if you're daring enough to see whats on the other side",
    "korea_title": "Korea",
    "korea_dates": "Dec 2026 – Jan 2027",
    # Optional line after the Korea pictures. Leave "" to hide it.
    "korea_note": (
        "This trips contains many firsts, to many to be even be counted. "
        "And I would not trade anything in the world for it. "
        "Cheers to many more trips together my one and only perfect wifey"
    ),
}


LETTERS = [
    letter(
        id="2027-01",
        month="January",
        label="A prelude",
        unlock="2026-12-31T00:00:00",
        # Already open. No midnight lock; she can open it when you tell her.
        # The card still reads Since 1 Jan 2027.
        since="2027-01-01T00:00:00",
        timezone="Asia/Seoul",
        title="Come back every month",
        body="""HII MY GORGEOUS AND BEAUTIFUL WIFEY, HAPPY NEW YEAR BAYY. I bet you thought I forgot about this tradition since we have been korea the past 3 weeks and have limited time to do this without you knowing hehe.

With that being said, I wanted to try something new this year and there the various letters for the year ahead! So remember to come back every month for a new letter!! I will update month by month and hopefully this is serve as some sort of a memory lane for us in the future too! You mean the whole world to me my beautiful and I cant wait to spend the rest of our lifes together.

And for this letter today. Can you believe it, our first trip to korea together, our first overseas trip beyond malaysia! I am so grateful and lucky to be able to be with you throughout the whole winter in another coountry and I cant wait to travel with you again in the future perhaps somewhere further hehe.

Happy new year once again my wifeyy, I love you to the moon and back~
""",
        # Same New Year's Day performance as the 2024 page. t=10 skips the intro.
        song="https://www.youtube.com/watch?v=gEHCXl4J9Qo&t=10",
        photos=[],
    ),
    letter(
        id="2027-02",
        month="February",
        label="Valentine's",
        unlock="2027-02-14T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for February",
        body="""PLACEHOLDER — body for February.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-03",
        month="March",
        label="Anniversary",
        unlock="2027-03-05T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for March",
        body="""PLACEHOLDER — body for March.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-04",
        month="April",
        label="Open when",
        unlock="2027-04-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for April",
        body="""PLACEHOLDER — body for April.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-05",
        month="May",
        label="Open when",
        unlock="2027-05-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for May",
        body="""PLACEHOLDER — body for May.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-06",
        month="June",
        label="Open when",
        unlock="2027-06-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for June",
        body="""PLACEHOLDER — body for June.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-07",
        month="July",
        label="Open when",
        unlock="2027-07-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for July",
        body="""PLACEHOLDER — body for July.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-08",
        month="August",
        label="Your convocation",
        unlock="2027-08-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for August",
        body="""PLACEHOLDER — body for August.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-09",
        month="September",
        label="Open when",
        unlock="2027-09-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for September",
        body="""PLACEHOLDER — body for September.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-10",
        month="October",
        label="Open when",
        unlock="2027-10-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for October",
        body="""PLACEHOLDER — body for October.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-11",
        month="November",
        label="Your birthday",
        unlock="2027-11-08T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for November",
        body="""PLACEHOLDER — body for November.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
    letter(
        id="2027-12",
        month="December",
        label="Closing the year",
        unlock="2027-12-01T00:00:00",
        timezone="Asia/Singapore",
        title="PLACEHOLDER — title for December",
        body="""PLACEHOLDER — body for December.

Replace this with the letter. A blank line starts a new paragraph.
""",
        song="",
        photos=[],
    ),
]
