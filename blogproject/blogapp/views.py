from django.shortcuts import render
from django.views.generic.base import TemplateView

# Create your views here.

# クラスベースビュー
class IndexView(TemplateView):
    template_name = 'index.html'



# 関数ベースビュー
def index_view(request):

    return render(request, 'index.html')
# def index_view(request):
#     '''トップページのビュー
    
#     テンプレートをレンダリングして戻り値として返す
    
#     Parameters:
#       request(HTTPRequest):
#           クライアントからのリクエスト情報を格納したHTTPRequestオブジェクト
    
#     Returns(HTTPResponse):
#         render()でテンプレートをレンダリングした結果
#     '''
#     # モデルBlogPostのオブジェクトにorder_by()を適用して
#     # BlogPostのレコードを投稿日時の降順で並べ替える
#     records = BlogPost.objects.order_by('-posted_at')
    
#     # render():
#     # 第1引数: HTTPRequestオブジェクト
#     # 第2引数: レンダリングするテンプレート
#     # 第3引数: テンプレートに引き渡すdict型のデータ
#     #         {任意のキー : クエリの結果(レコードのリスト)}
#     return render(
#         request, 'index.html', {'orderby_records': records})