# 선수 데이터 로드 (구글 스프레드시트에서)
url = 'https://drive.google.com/file/d/12NML8lz5ceV3TNIvKdFef-pqE82lKPwk/view?usp=sharing'
file_id = url.split('/d/')[1].split('/edit')[0]
download_url = f'https://docs.google.com/spreadsheets/d/{file_id}/export?format=csv'

print(download_url)
