using System.Windows;
using System.Windows.Automation;

namespace ElkwApp.Views;

/// <summary>Rückfrage-Dialog: Esc = Abbrechen (IsCancel), Enter = Bestätigen (IsDefault, hat den Fokus).</summary>
public partial class ConfirmDialog : Window
{
    public ConfirmDialog(string title, string text, string confirmText)
    {
        InitializeComponent();
        Title = title;
        TitleText.Text = title;
        BodyText.Text = text;
        ConfirmButton.Content = confirmText;
        AutomationProperties.SetName(this, title);
        Loaded += (_, _) => ConfirmButton.Focus();
    }

    private void OnConfirm(object sender, RoutedEventArgs e) => DialogResult = true;
}
