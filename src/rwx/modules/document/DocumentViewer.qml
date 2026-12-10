import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Pdf

import Rwx.Base

BaseViewer {
    id: root

    PdfDocument {
        id: pdf
        source: root.controller.source
    }

    PdfMultiPageView {
        anchors.fill: parent
        document: pdf
    }
}
