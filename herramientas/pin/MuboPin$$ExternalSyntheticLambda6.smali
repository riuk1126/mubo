.class public final synthetic Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Landroid/view/View$OnLongClickListener;


# instance fields
.field public final synthetic f$0:Lcom/arquizo/protop/MuboPin;

.field public final synthetic f$1:Landroid/webkit/WebView;


# direct methods
.method public synthetic constructor <init>(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;)V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;->f$0:Lcom/arquizo/protop/MuboPin;

    iput-object p2, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;->f$1:Landroid/webkit/WebView;

    return-void
.end method


# virtual methods
.method public final onLongClick(Landroid/view/View;)Z
    .locals 2

    iget-object v0, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;->f$0:Lcom/arquizo/protop/MuboPin;

    iget-object v1, p0, Lcom/arquizo/protop/MuboPin$$ExternalSyntheticLambda6;->f$1:Landroid/webkit/WebView;

    invoke-static {v0, v1, p1}, Lcom/arquizo/protop/MuboPin;->$r8$lambda$tdq3ISCO3cEl80inbsW22scsOlg(Lcom/arquizo/protop/MuboPin;Landroid/webkit/WebView;Landroid/view/View;)Z

    move-result p1

    return p1
.end method
