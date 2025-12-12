import streamlit as st

# 修改标签页的文字和图标
st.set_page_config(page_title="音乐", page_icon="🎶")

st.title("🎵简易音乐播放器")
st.markdown("**使用Streamlit制作的简单音乐播放器，支持切歌和基本播放控制**")

# 初始化当前歌曲索引
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

# 音乐数据
musics = [
    {
        'url': "https://music.163.com/song/media/outer/url?id=2742793325.mp3",
        'text': "专辑封面",
        'name': "小桥流水",
        'author': "十四SAMWISE / Wenasa黄嘉雯",
        'time': "3:28",
        'photo': "http://p1.music.126.net/npV6m4OuqUtKHCtfLpBPqw==/109951171968035852.jpg?param=177y177"
    },
    {
        'url': "https://music.163.com/song/media/outer/url?id=2699981984.mp3",
        'text': "专辑封面",
        'name': "云外有风",
        'author': "王唯旖",
        'time': "3:40",
        'photo': "http://p1.music.126.net/luk6WQEoDhDJPCYU8ZxfxA==/109951172021999210.jpg?param=130y130"
    },
    {
        'url': "https://music.163.com/song/media/outer/url?id=1336856449.mp3",
        'text': "专辑封面",
        'name': "告白",
        'author': "沈以诚",
        'time': "4:10",
        'photo': "http://p1.music.126.net/4xF8d6QNMy-TKYMy2AUwCQ==/109951163803974764.jpg?param=130y130"
    }
]

# 当前歌曲信息
songs = musics[st.session_state['ind']]

# 切歌函数
def lastMus():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(musics)

def nextMus():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(musics)

# 布局,左侧封面图,右侧歌曲信息
c1, c2 = st.columns([1, 2])
with c1:
    # 显示专辑封面
    st.image(songs['photo'], caption=songs['text'])

with c2:
    # 歌曲信息展示
    st.subheader(songs['name'])
    st.text(f"🎤歌手：{songs['author']}")
    st.text(f"⏱时长：{songs['time']}")

# 切歌按钮容器
a1, a2 = st.columns(2)
with a1:
    st.button("上一首⏮︎", on_click=lastMus, use_container_width=True)
with a2:
    st.button("⏭︎下一首", on_click=nextMus, use_container_width=True)

# 播放歌曲音频
st.audio(songs['url'], format="audio/mp3")
