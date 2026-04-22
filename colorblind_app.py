import streamlit as st
import numpy as np
import cv2
from PIL import Image
import io  # 添加这行导入
from colorblind import colorblind

st.set_page_config(page_title="色盲模拟工具", page_icon="🖼️")
st.title("🖼️ 色盲模拟工具")
st.write("上传彩色图片，选择色盲类型，生成患者眼中的模拟效果。")

# 类型映射：显示中文，内部英文
type_map = {
    '红弱 (Protanopia)': 'protanopia',
    '绿弱 (Deuteranopia)': 'deuteranopia',
    '蓝弱 (Tritanopia)': 'tritanopia'
}

# 文件上传
uploaded_file = st.file_uploader("选择图片 (JPG/PNG)", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    # 显示原图
    image = Image.open(uploaded_file)
    st.image(image, caption="📸 原图", use_column_width=True)
    
    # 选择色盲类型
    selected_type = st.selectbox("选择色盲类型：", list(type_map.keys()))
    cb_type = type_map[selected_type]
    
    # 生成按钮
    if st.button("🎨 生成色盲模拟图", type="primary"):
        with st.spinner("正在模拟色盲视觉..."):
            # 转换为 numpy 数组和 OpenCV BGR 格式
            img_array = np.array(image)
            img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
            
            # 应用色盲模拟
            simulated_bgr = colorblind.simulate_colorblindness(img_bgr, colorblind_type=cb_type)
            
            # 转换回 RGB 显示
            simulated_rgb = cv2.cvtColor(simulated_bgr, cv2.COLOR_BGR2RGB)
            simulated_image = Image.fromarray(simulated_rgb)
            
            # 显示结果
            st.image(simulated_image, caption=f"👁️ {selected_type} 效果", use_column_width=True)
            
            # 下载按钮
            buf = io.BytesIO()
            simulated_image.save(buf, format='PNG')
            byte_im = buf.getvalue()
            st.download_button(
                label="⬇️ 下载模拟图",
                data=byte_im,
                file_name=f"{cb_type}_simulation.png",
                mime="image/png"
            )

st.markdown("---")
st.info("💡 基于 colorblind 库。支持常见色盲类型模拟。")
