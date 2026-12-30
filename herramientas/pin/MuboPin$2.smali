.class Lcom/arquizo/protop/MuboPin$2;
.super Landroid/webkit/WebChromeClient;
.source "MuboPin.java"


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/arquizo/protop/MuboPin;->nueva()Landroid/webkit/WebView;
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:Lcom/arquizo/protop/MuboPin;


# direct methods
.method constructor <init>(Lcom/arquizo/protop/MuboPin;)V
    .locals 0

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 139
    invoke-direct {p0}, Landroid/webkit/WebChromeClient;-><init>()V

    return-void
.end method


# virtual methods
.method public onCloseWindow(Landroid/webkit/WebView;)V
    .locals 1

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 145
    invoke-static {v0}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgethija(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;

    move-result-object v0

    if-ne p1, v0, :cond_0

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mcerrarHija(Lcom/arquizo/protop/MuboPin;)V

    :cond_0
    return-void
.end method

.method public onCreateWindow(Landroid/webkit/WebView;ZZLandroid/os/Message;)Z
    .locals 1

    if-nez p3, :cond_0

    const/4 p1, 0x0

    return p1

    :cond_0
    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    .line 142
    invoke-static {p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mcerrarHija(Lcom/arquizo/protop/MuboPin;)V

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$mnueva(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;

    move-result-object p2

    invoke-static {p1, p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fputhija(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;)V

    iget-object p1, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {p1}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgetcaja(Lcom/arquizo/protop/MuboPin;)Landroid/widget/FrameLayout;

    move-result-object p1

    iget-object p2, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgethija(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;

    move-result-object p2

    new-instance p3, Landroid/widget/FrameLayout$LayoutParams;

    const/4 v0, -0x1

    invoke-direct {p3, v0, v0}, Landroid/widget/FrameLayout$LayoutParams;-><init>(II)V

    invoke-virtual {p1, p2, p3}, Landroid/widget/FrameLayout;->addView(Landroid/view/View;Landroid/view/ViewGroup$LayoutParams;)V

    .line 143
    iget-object p1, p4, Landroid/os/Message;->obj:Ljava/lang/Object;

    check-cast p1, Landroid/webkit/WebView$WebViewTransport;

    iget-object p2, p0, Lcom/arquizo/protop/MuboPin$2;->this$0:Lcom/arquizo/protop/MuboPin;

    invoke-static {p2}, Lcom/arquizo/protop/MuboPin;->-$$Nest$fgethija(Lcom/arquizo/protop/MuboPin;)Landroid/webkit/WebView;

    move-result-object p2

    invoke-virtual {p1, p2}, Landroid/webkit/WebView$WebViewTransport;->setWebView(Landroid/webkit/WebView;)V

    invoke-virtual {p4}, Landroid/os/Message;->sendToTarget()V

    const/4 p1, 0x1

    return p1
.end method
