from pyscript import document

# LIST OF CLASS ACTIVITIES

activities = [

    {
        "image": "foofair.jpg",
        "title": "Food Fair & Minimart",
        "caption": "December 5, 2025"
    },

    {
        "image": "chrimas.jpg",
        "title": "Christmas Party",
        "caption": "December 18, 2025"
    },

    {
        "image": "jco.jpg",
        "title": "Joint Camp Out",
        "caption": "January 19-20, 2026"
    },

    {
        "image": "intrems.jpg",
        "title": "Intramurals",
        "caption": "March 25-26, 2026"
    },

    {
        "image": "congress.jpg",
        "title": "CAT Graduation",
        "caption": "April 20, 2026"
    },

    {
        "image": "lastday.jpg",
        "title": "Last Day of School",
        "caption": "May 15, 2026"
    }

]

# GET GALLERY CONTAINER

gallery = document.getElementById("gallery")

# DISPLAY ALL CARDS

for activity in activities:

    card = f"""
    <div class="col-lg-4 col-md-6">

        <div class="card shadow h-100">

            <img src="{activity['image']}"
                 class="card-img-top">

            <div class="card-body">

                <h5 class="card-title">
                    {activity['title']}
                </h5>

                <p class="card-text">
                    {activity['caption']}
                </p>

            </div>

        </div>

    </div>
    """

    gallery.innerHTML += card