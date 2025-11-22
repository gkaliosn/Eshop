from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from flask_cors import CORS
from bson import ObjectId
import numpy as np

app = Flask(__name__)
CORS(app)
app.config["MONGO_URI"] = "mongodb://mongo:27017/bookshop"
mongo = PyMongo(app)


@app.route('/search', methods=['GET'])
def search_products():
  try:
    term = request.args.get('name', '').strip()

    if term:
      query = {"$text": {"$search": term}}
      products = list(mongo.db.products.find(query).sort("price", -1))

    else:
      products = list(mongo.db.products.find())
      
    for product in products:
      product['_id'] = str(product['_id'])
        
    return jsonify(products)
    
  except Exception as e:
    return jsonify({"error": str(e)}), 500


@app.route('/like', methods=['POST'])
def like_product():
  try:
        if not request.is_json:
            return jsonify({"error": "Request must be JSON"}), 400

        data = request.get_json()
        product_id = data.get('id')

        if not product_id:
            return jsonify({"error": "Product ID is required"}), 400

        # Προσπάθεια μετατροπής σε ObjectId
        try:
            object_id = ObjectId(str(product_id))
        except Exception as e:
            return jsonify({"error": f"Invalid ObjectId: {e}"}), 400

        result = mongo.db.products.update_one(
            {"_id": object_id},
            {"$inc": {"likes": 1}}
        )

        if result.matched_count == 0:
            return jsonify({"error": "Product not found"}), 404

        return jsonify({"success": True}), 200

  except Exception as e:
        return jsonify({"error": str(e)}), 500

#Gets the 5 most popular products by likes
@app.route('/popular-products', methods=['GET'])
def popular_products():
  try:
    products = list(mongo.db.products.find().sort("likes", -1).limit(5))
        
    for product in products:
      product['_id'] = str(product['_id'])
      if 'likes' not in product:
        product['likes'] = 0
        
    return jsonify(products)
    
  except Exception as e:
    return jsonify({"error": str(e)}), 500


@app.route('/count-products', methods=['GET'])
def count_products():
    try:
        count = mongo.db.products.count_documents({})
        return jsonify({"total_products": count})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

#initialization of the Index
@app.route('/init-index', methods=['GET'])
def init_index():
    mongo.db.products.create_index([("name", "text")])
    return jsonify({"message": "Text index created"}), 200


def initialaze_products():
  if mongo.db.products.count_documents({}) == 0:
    products = [
      {
          "name": "Σκάκι. Μια περιπέτεια σε 64 τετράγωνα",
          "description": "Το σκάκι, εκτός από παιχνίδι, είναι μια περιπέτεια σε 64 τετράγωνα! Μέσα από έναν ευχάριστο διάλογο, μαθαίνουν σκάκι παιδιά (και μεγάλοι) με τρόπο διασκεδαστικό.",
          "price": 6.00,
          "likes": 0,
          "image": "assets/books/e1.jpg"
      },
      {
          "name": "Το ημερολόγιο της Άννας Φρανκ",
          "description": "Η προσωπική μαρτυρία μιας έφηβης Εβραίας που κρύβεται από τους Ναζί κατά τον Β΄ Παγκόσμιο Πόλεμο. Ένα από τα πιο συγκινητικά και δυνατά ντοκουμέντα της εποχής.",
          "price": 7.30,
          "likes": 0,
          "image": "assets/books/e2.jpg"
      },
      {
          "name": "Ο Μικρός Πρίγκιπας",
          "description": "Μια αλληγορική ιστορία για την αγάπη, τη μοναξιά και το νόημα της ζωής, μέσα από τα μάτια ενός μικρού πρίγκιπα από άλλον πλανήτη.",
          "price": 8.60,
          "likes": 0,
          "image": "assets/books/e3.jpg"
      },
      {
          "name": "Όλιβερ Τουίστ",
          "description": "Η ιστορία ενός μικρού ορφανού που προσπαθεί να επιβιώσει σε έναν σκληρό κόσμο, γεμάτο αδικία και κινδύνους.",
          "price": 9.90,
          "likes": 0,
          "image": "assets/books/e4.jpg"
      },
      {
          "name": "Χωρίς Οικογένεια",
          "description": "Ο μικρός Ρεμί ταξιδεύει με έναν περιπλανώμενο μουσικό και ζώα, αναζητώντας την οικογένειά του και τη θέση του στον κόσμο.",
          "price": 10.20,
          "likes": 0,
          "image": "assets/books/e5.jpg"
      },
      {
          "name": "Η Αλίκη στη Χώρα των Θαυμάτων",
          "description": "Μια αλλόκοτη, φανταστική περιπέτεια με μαγικά πλάσματα και παράλογες καταστάσεις, μέσα από την περιπέτεια της Αλίκης.",
          "price": 11.50,
          "likes": 0,
          "image": "assets/books/e6.jpg"
      },
      {
          "name": "Η Μαύρη Καλλονή",
          "description": "Η ζωή ενός αλόγου αφηγημένη από το ίδιο, με έμφαση στην καλοσύνη, τη σκληρότητα και την αξία της φροντίδας.",
          "price": 12.80,
          "likes": 0,
          "image": "assets/books/e7.jpg"
      },
      {
          "name": "Οι Περιπέτειες του Τομ Σόγιερ",
          "description": "Σκανταλιές, ελευθερία και περιπέτεια στις όχθες του Μισισιπή, με τον αξέχαστο Τομ και τους φίλους του.",
          "price": 13.70,
          "likes": 0,
          "image": "assets/books/e8.jpg"
      },
      {
          "name": "Ο Γύρος του Κόσμου σε 80 Ημέρες",
          "description": "Ο κύριος Φιλέας Φογκ προσπαθεί να κάνει τον γύρο του κόσμου μέσα σε 80 μέρες — με τρένα, καράβια και πολλές εκπλήξεις.",
          "price": 14.20,
          "likes": 0,
          "image": "assets/books/e9.jpg"
      },
      {
          "name": "Το Καπλάνι της Βιτρίνας",
          "description": "Μια τρυφερή ιστορία ενηλικίωσης δύο κοριτσιών στην προπολεμική Ελλάδα, γεμάτη μνήμες και συναισθήματα.",
          "price": 15.00,
          "likes": 0,
          "image": "assets/books/e10.jpg"
      },
      {
          "name": "Τα Ψηλά Βουνά",
          "description": "Ένα εκπαιδευτικό ταξίδι παιδιών στη φύση, που συνδυάζει τη γνώση, την ελευθερία και την αγάπη για την Ελλάδα.",
          "price": 16.30,
          "likes": 0,
          "image": "assets/books/e11.jpg"
      },
      {
          "name": "Οι Πέντε Φίλοι",
          "description": "Πέντε φίλοι λύνουν μυστήρια και ζουν συναρπαστικές περιπέτειες, με θάρρος και ομαδικότητα.",
          "price": 17.40,
          "likes": 0,
          "image": "assets/books/e12.jpg"
      },
      {
          "name": "Το Μολυβένιο Στρατιωτάκι",
          "description": "Μια ρομαντική και δραματική ιστορία αγάπης και αφοσίωσης με ήρωα ένα μολυβένιο στρατιωτάκι.",
          "price": 18.70,
          "likes": 0,
          "image": "assets/books/e13.jpg"
      },
      {
          "name": "Η Μικρή Γοργόνα",
          "description": "Μια γοργόνα ερωτεύεται έναν άνθρωπο και θυσιάζει τη φωνή της για την αγάπη, με τίμημα τη δική της ύπαρξη.",
          "price": 19.90,
          "likes": 0,
          "image": "assets/books/e14.jpg"
      },
      {
          "name": "Το Ασχημόπαπο",
          "description": "Το παπί που όλοι απορρίπτουν τελικά μεταμορφώνεται σε έναν υπέροχο κύκνο – μια ιστορία αυτογνωσίας και αποδοχής.",
          "price": 21.10,
          "likes": 0,
          "image": "assets/books/e15.jpg"
      },
      {
          "name": "Το Κοριτσάκι με τα Σπίρτα",
          "description": "Μια τραγική ιστορία ενός φτωχού κοριτσιού που ψάχνει λίγη ζεστασιά την παραμονή της Πρωτοχρονιάς.",
          "price": 22.30,
          "likes": 0,
          "image": "assets/books/e16.jpg"
      },
      {
          "name": "Το Διπλό Ταξίδι",
          "description": "Ένα κορίτσι ανακαλύπτει το παρελθόν της γιαγιάς της και ζει ένα διπλό ταξίδι — στον χρόνο και την ψυχή.",
          "price": 23.50,
          "likes": 0,
          "image": "assets/books/e17.jpg"
      },
      {
          "name": "Η Χαμένη Βιβλιοθήκη",
          "description": "Ένα μυστήριο με φόντο τα βιβλία, που φέρνει παιδιά κοντά στη μαγεία της ανάγνωσης και την αναζήτηση της γνώσης.",
          "price": 24.00,
          "likes": 0,
          "image": "assets/books/e18.jpg"
      },
      {
          "name": "Το Αγόρι, ο Τυφλοπόντικας, η Αλεπού και το Άλογο",
          "description": "Μια ποιητική, εικονογραφημένη ιστορία για την καλοσύνη, τη φιλία και τη σημασία του να είμαστε ο εαυτός μας.",
          "price": 12.00,
          "likes": 0,
          "image": "assets/books/e19.jpg"
      },
      {
          "name": "Η Άννα Κατάμπρα",
          "description": "Η Άννα, μια μικρή μάγισσα, ζει φανταστικές περιπέτειες, γεμάτες μαγεία, ανατροπές και αυτοπεποίθηση.",
          "price": 5.50,
          "likes": 0,
          "image": "assets/books/e20.jpg"
      }
    ]
    mongo.db.products.create_index([("name", "text")])
    mongo.db.products.insert_many(products)
    print("Products initialized.")

if __name__ == '__main__':
    print("Initializing products...")
    initialaze_products()
    print(f"{mongo.db.products.count_documents({})} products in the database.")
    app.run(debug=True, host="0.0.0.0", port=5000)
    