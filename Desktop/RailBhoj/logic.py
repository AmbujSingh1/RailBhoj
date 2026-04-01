import streamlit as st
import database as db

# Detailed Menu with Categories
FOOD_MENU = {
    "☕ Beverages": {
        "Masala Chai": 20,
        "Coffee": 30,
        "Rail Neer (1L)": 15,
        "Cold Drink (500ml)": 40
    },
    "🥪 Breakfast": {
        "Bread Omelette": 60,
        "Veg Cutlet (2pc)": 50,
        "Idli Vada Combo": 70,
        "Poha": 45
    },
    "🍛 Main Course": {
        "Veg Standard Thali": 120,
        "Chicken Biryani": 180,
        "Egg Curry with Rice": 140,
        "Paneer Butter Masala & Roti": 160
    },
    "🍪 Snacks": {
        "Samosa (2pc)": 30,
        "Potato Chips": 20,
        "Roasted Peanuts": 35
    }
}

def show_passenger_ui(username):
    st.title(f"🚄 RailBhoj: Welcome {username}")
    
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Explore Menu")
        selected_cart = []
        total_bill = 0
        
        # Display menu by category
        for category, items in FOOD_MENU.items():
            with st.expander(category):
                for dish, price in items.items():
                    # Create a unique key for each checkbox
                    if st.checkbox(f"{dish} - ₹{price}", key=f"chk_{dish}"):
                        selected_cart.append(dish)
                        total_bill += price

    with col2:
        st.subheader("📋 Order Details")
        pnr = st.text_input("10-Digit PNR", max_chars=10)
        seat = st.text_input("Coach-Seat (e.g., B2-44)")
        
        st.write("---")
        st.write(f"**Items:** {', '.join(selected_cart) if selected_cart else 'None'}")
        st.write(f"### Total: ₹{total_bill}")
        
        if st.button("Confirm & Pay"):
            if pnr and seat and selected_cart:
                db.add_order(pnr, seat, ", ".join(selected_cart), total_bill)
                st.success("Order Placed! The pantry staff will reach your seat shortly.")
                st.balloons()
            else:
                st.error("Please provide PNR/Seat and select at least one item.")

def show_canteen_ui(username):
    st.title("👨‍🍳 Kitchen Control Center")
    st.write(f"Staff on Duty: **{username}**")
    
    if st.button("🔄 Refresh Orders"):
        st.rerun()

    orders = db.get_all_orders()
    if orders.empty:
        st.info("No active orders from passengers.")
    else:
        # Displaying as a clean table with the new 'Total' column
        st.dataframe(orders, use_container_width=True)
        
        # Simple analytic metric
        total_revenue = orders['total'].sum()
        st.sidebar.metric("Total Revenue", f"₹{total_revenue}")