import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

ToolBar {
    id: root

    required property var info
    property Component statusLeft: null
    property Component statusRight: null

    position: ToolBar.Footer
    implicitHeight: 32
    rightPadding: 0
    leftPadding: 0

    RowLayout {
        id: leftStatus
        anchors {
            top: parent.top
            left: parent.left
            bottom: parent.bottom
        }
        spacing: 0

        StatusLabel {
            Layout.fillHeight: true
            text: info.formattedSize
        }

        Loader {
            Layout.fillHeight: true
            sourceComponent: root.statusLeft
        }
    }

    RowLayout {
        id: rightStatus
        anchors {
            top: parent.top
            right: parent.right
            bottom: parent.bottom
        }
        spacing: 0

        Loader {
            Layout.fillHeight: true
            sourceComponent: root.statusRight
        }
    }
}
