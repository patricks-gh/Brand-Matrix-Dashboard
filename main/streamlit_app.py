import streamlit as st
import duckdb
import pandas as pd
import plotly.express as px
from config.settings import THE_BEAUTY_HUB_DB_PATH

# Page Configuration
st.set_page_config(page_title="Brand Matrix", layout="wide")

# =============================================================================================================================================================================
#  CSS STYLING 
# =============================================================================================================================================================================

st.markdown("""
    <style>
        .block-container {
            padding-top: 2rem;
            padding-bottom: 5rem;
        }
        
        /* The New Top Brand Text Glow */
        @keyframes glow-brand-pulse {
            0% { text-shadow: 0 0 5px currentcolor; }
            50% { text-shadow: 0 0 15px currentcolor, 0 0 30px currentcolor; }
            100% { text-shadow: 0 0 5px currentcolor; }
        }
        .glow-brand {
            animation: glow-brand-pulse 2.5s infinite ease-in-out;
        }
        
        /* The Premium Banner Cards Hover Effect */
        .premium-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.1) !important;
        }
    </style>
""", unsafe_allow_html=True)


# =============================================================================================================================================================================
#  DATA LOADERS
# =============================================================================================================================================================================

@st.cache_data
def load_metrics():
    with duckdb.connect(database=str(THE_BEAUTY_HUB_DB_PATH), read_only=True) as con:
        df = con.sql("SELECT * FROM agg_brand_metrics ORDER BY product_min_count DESC").df()
    return df

@st.cache_data
def load_catalog():
    with duckdb.connect(database=str(THE_BEAUTY_HUB_DB_PATH), read_only=True) as con:
        df = con.sql("""
            SELECT 
                product_brand as 'Brand Name', 
                product_count as 'Product Count', 
                product_brand_size as 'Tier' 
            FROM agg_brand_catalog 
            ORDER BY product_count DESC
        """).df()
    return df

@st.cache_data
def load_product_types():
    with duckdb.connect(database=str(THE_BEAUTY_HUB_DB_PATH), read_only=True) as con:
        df = con.sql("""
            SELECT 
                product_type as 'Product Type', 
                product_count as 'Total Items' 
            FROM agg_product_type 
            WHERE product_type IS NOT NULL AND trim(product_type) != ''
            ORDER BY product_count DESC
        """).df()
    return df

df_metrics = load_metrics()
df_catalog = load_catalog()
df_types = load_product_types() 

total_brands = df_metrics['product_total_brands_in_tier'].sum()
total_products = df_metrics['product_total_products_in_tier'].sum()

df_metrics['brand_pct'] = (df_metrics['product_total_brands_in_tier'] / total_brands) * 100
df_metrics['product_pct'] = (df_metrics['product_total_products_in_tier'] / total_products) * 100

total_types_count = df_types['Total Items'].sum()
df_types['type_pct'] = (df_types['Total Items'] / total_types_count) * 100

PREMIUM_COLORS = {
    'Large (40+ Products)': '#ECBC55',  
    'Medium (20-39 Products)': '#834C69', 
    'Small (<20 Products)': '#278EA5'   
}

SHORT_NAMES = {
    'Large (40+ Products)': 'Large',
    'Medium (20-39 Products)': 'Medium',
    'Small (<20 Products)': 'Small'
}

EXTENDED_PALETTE = ['#278EA5', '#834C69', '#ECBC55', '#1E3E62', '#FF6500', '#0B192C', '#D97A8B', '#A2C2B5', '#511D43', '#003161']
TYPE_COLORS = {row['Product Type']: EXTENDED_PALETTE[i % len(EXTENDED_PALETTE)] for i, row in df_types.iterrows()}

# =============================================================================================================================================================================
#  HEADER
# =============================================================================================================================================================================

header_col1, header_col2 = st.columns(2)

with header_col1:
    st.markdown("<h2 style='margin-bottom: 0px; color: #333333;'>The Beauty Hub</h2>", unsafe_allow_html=True)
    st.markdown("<p style='color: #7f8c8d; font-size: 18px; margin-top: -5px;'>Metro Manila, Philippines</p>", unsafe_allow_html=True)

with header_col2:
    st.markdown("<div style='text-align: right;'><h2 style='margin-bottom: 0px; color: #333333;'>Brand Matrix</h2></div>", unsafe_allow_html=True)
    st.markdown("<div style='text-align: right;'><p style='color: #7f8c8d; font-size: 18px; margin-top: -5px; margin-right: 20px';>Brand Catalog Size & Distribution</p></div>", unsafe_allow_html=True)

st.divider()


# =============================================================================================================================================================================
#  DISTRIBUTION PIE CHART
# =============================================================================================================================================================================

col1, col2 = st.columns(2)


with col1:
    st.subheader("Vendor Fragmentation")
    st.caption("How many individual brands make up our catalog?")
    
    chart_col, legend_col = st.columns([1.2, 1])
    
    with chart_col:
        fig1 = px.pie(
            df_metrics, names='product_brand_size', values='product_total_brands_in_tier',
            hole=0.55, color='product_brand_size', color_discrete_map=PREMIUM_COLORS
        )
        fig1.update_traces(textinfo='none', hoverinfo='label+percent+value')
        fig1.update_layout(
            showlegend=False, height=350, margin=dict(t=10, b=10, l=10, r=10),
            annotations=[dict(text=f"<b>{total_brands}</b><br>Brands", x=0.5, y=0.5, font_size=24, showarrow=False)]
        )
        st.plotly_chart(fig1, use_container_width=True)
        
    with legend_col:
        st.write("") 
        st.write("")
        for index, row in df_metrics.iterrows():
            tier = row['product_brand_size']
            color = PREMIUM_COLORS[tier]
            pct = row['brand_pct']
            raw_count = row['product_total_brands_in_tier']
            
            st.markdown(f"""
                <p style='font-weight: bold; margin-bottom: -15px; font-size: 16px; color: black;'>
                    <span style='display: inline-block; width: 14px; height: 14px; background-color: {color}; margin-right: 8px; vertical-align: middle; border-radius: 2px;'></span>
                    {tier}
                </p>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
                <h2 style='margin-top: 0px; color: {color};'>
                    <span>{pct:.1f}%</span>
                    <span style='font-size: 18px; color: #7f8c8d; font-weight: normal; text-shadow: none;'> ({raw_count})</span>
                </h2>
            """, unsafe_allow_html=True)

with col2:
    st.subheader("Inventory Concentration")
    st.caption("How much of our shelf space do these brands take up?")
    
    chart_col2, legend_col2 = st.columns([1.2, 1])
    
    with chart_col2:
        fig2 = px.pie(
            df_metrics, names='product_brand_size', values='product_total_products_in_tier',
            hole=0.55, color='product_brand_size', color_discrete_map=PREMIUM_COLORS
        )
        fig2.update_traces(textinfo='none', hoverinfo='label+percent+value')
        fig2.update_layout(
            showlegend=False, height=350, margin=dict(t=10, b=10, l=10, r=10),
            annotations=[dict(text=f"<b>{total_products:.0f}</b><br>Products", x=0.5, y=0.5, font_size=24, showarrow=False)]
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    with legend_col2:
        st.write("") 
        st.write("")
        for index, row in df_metrics.iterrows():
            tier = row['product_brand_size']
            color = PREMIUM_COLORS[tier]
            pct = row['product_pct']
            raw_count = row['product_total_products_in_tier']
            
            st.markdown(f"""
                <p style='font-weight: bold; margin-bottom: -15px; font-size: 16px; color: black;'>
                    <span style='display: inline-block; width: 14px; height: 14px; background-color: {color}; margin-right: 8px; vertical-align: middle; border-radius: 2px;'></span>
                    {tier}
                </p>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
                <h2 style='margin-top: 0px; color: {color};'>
                    <span>{pct:.1f}%</span>
                    <span style='font-size: 18px; color: #7f8c8d; font-weight: normal; text-shadow: none;'> ({raw_count})</span>
                </h2>
            """, unsafe_allow_html=True)

# =============================================================================================================================================================================
#  TOP PERFORMERS CARD 
# =============================================================================================================================================================================
            
st.markdown("<br><br>", unsafe_allow_html=True)

st.subheader("Category Leaders")
st.caption("The absolute highest volume brands across each tier.")
st.write("")

banner_cols = st.columns(3)

for idx, (tier, color) in enumerate(PREMIUM_COLORS.items()):
    tier_data = df_catalog[df_catalog['Tier'] == tier]
    
    if not tier_data.empty:
        top_brand_name = tier_data.iloc[0]['Brand Name']
        top_brand_count = tier_data.iloc[0]['Product Count']
    else:
        top_brand_name = "No Brands"
        top_brand_count = 0
        
    short_tier_name = SHORT_NAMES[tier]
    
    with banner_cols[idx]:
        st.markdown(f"""
            <div class="premium-card" style="
                background-color: #f8f9fa; 
                border-top: 5px solid {color}; 
                padding: 25px 30px; 
                border-radius: 8px; 
                box-shadow: 0 4px 8px rgba(0,0,0,0.05);
                display: flex;
                flex-direction: column;
                align-items: flex-start; 
                justify-content: center;
                text-align: left;
                transition: all 0.2s ease-in-out;
            ">
                <p style="color: #7f8c8d; font-size: 14px; text-transform: uppercase; letter-spacing: 1.5px; margin: 0 0 10px 0;">
                    Top Brand ({short_tier_name})
                </p>
                <h3 class="glow-brand" style="color: {color}; margin: 0 0 10px 0; font-size: 38px; font-weight: 900; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 100%;">
                    {top_brand_name}
                </h3>
                <p style="color: #333333; font-weight: 600; font-size: 18px; margin: 0;">
                    {top_brand_count} Products
                </p>
            </div>
        """, unsafe_allow_html=True)

# =============================================================================================================================================================================
#  PRODUCT TYPE DISTRIBUTION (TABLE+CHART)
# =============================================================================================================================================================================
        
st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()

st.subheader("Product Type Distribution")
st.caption("Breakdown of our inventory by specific product categories.")
st.write("")

type_col1, type_col2 = st.columns([1, 1.6])

with type_col1:
    st.dataframe(
        df_types[['Product Type', 'Total Items']], 
        use_container_width=True, 
        hide_index=True, 
        height='content',
        column_config={
            "Product Type": st.column_config.TextColumn(
                "Product Type",
                width="large",
            ),
            "Total Items": st.column_config.NumberColumn(
                "Total Items",
                help="Number of products in this category",
                format="%d",
                width="small",
            )
        }
    )

with type_col2:

    left_spacer, pie_col, mid_spacer, type_leg_area = st.columns([0.4, 1.9, 0.1, 1.2])
    
    with left_spacer:
        st.write("") 
        
    with pie_col:
        fig3 = px.pie(
            df_types, 
            names='Product Type', 
            values='Total Items',
            hole=0.65,
            color='Product Type',
            color_discrete_map=TYPE_COLORS
        )
        fig3.update_traces(textinfo='none', hoverinfo='label+percent+value')
        
        fig3.update_layout(
            showlegend=False, 
            height=360, 
            margin=dict(t=0, b=0, l=0, r=0),
            annotations=[dict(text=f"<b>{total_types_count:.0f}</b><br>Total", x=0.5, y=0.5, font_size=24, showarrow=False)]
        )
        st.plotly_chart(fig3, use_container_width=True)

    with mid_spacer:
        st.write("") 

    with type_leg_area:
        st.write("") 
        
        grid_html = '<div style="display: grid; grid-template-columns: max-content max-content; column-gap: 30px; row-gap: 15px; align-items: start;">'
        
        for index, row in df_types.iterrows():
            p_type = row['Product Type']
            color = TYPE_COLORS[p_type]
            pct = row['type_pct']
            raw_count = row['Total Items']
            
            grid_html += "<div>"
            grid_html += "<p style='font-weight: bold; margin-bottom: -5px; margin-top: 0px; font-size: 14px; color: black;'>"
            grid_html += f"<span style='display: inline-block; width: 14px; height: 14px; background-color: {color}; margin-right: 8px; vertical-align: middle; border-radius: 2px;'></span>"
            grid_html += f"{p_type}</p>"
            grid_html += f"<h3 style='margin-top: 0px; margin-bottom: 0px; color: {color}; font-size: 22px;'>"
            grid_html += f"<span>{pct:.1f}%</span>"
            grid_html += f"<span style='font-size: 15px; color: #7f8c8d; font-weight: normal; text-shadow: none;'> ({raw_count})</span>"
            grid_html += "</h3></div>"
            
        grid_html += '</div>' 
        
        st.markdown(grid_html, unsafe_allow_html=True)

# =============================================================================================================================================================================
#  INTERACTIVE DATA TABLE
# =============================================================================================================================================================================
        
st.markdown("<br>", unsafe_allow_html=True)
st.divider()
st.subheader("Brand Catalog Details")

selected_tier = st.selectbox("Filter by Brand Size:", ["All Categories"] + list(df_metrics['product_brand_size']))

if selected_tier != "All Categories":
    df_filtered = df_catalog[df_catalog['Tier'] == selected_tier]
else:
    df_filtered = df_catalog

st.dataframe(df_filtered, use_container_width=True, hide_index=True)