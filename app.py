from flask import Flask, request, send_file
import yt_dlp
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_video():
    video_id = request.args.get('id')
    if not video_id:
        return {"error": "No ID provided"}, 400
    
    url = f"https://www.youtube.com/watch?v={video_id}"
    output_file = f"/tmp/{video_id}.mp4"
    
    # 영상과 소리를 합쳐서 최고 화질 MP4로 다운로드하는 옵션
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': output_file,
        'merge_output_format': 'mp4',
        'quiet': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        # n8n으로 완성된 파일 전송
        return send_file(output_file, as_attachment=True)
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == '__main__':
    # 서버 실행 (Render.com 호환)
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 10000)))
