pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import Rwx.Base

BaseViewer {
    id: root

    property Component statusLeft: Component {
        RowLayout {
            spacing: 0

            StatusLabel {
                Layout.fillHeight: true
                text: "READ-Mode"
            }
        }
    }

    StackLayout {
        anchors.fill: parent
        currentIndex: {
            if (root.controller.loading)
                return 0;
            if (root.controller.error)
                return 1;
            return 2;
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: `Loading file\n${root.controller.info.path}`
            font: fontMetrics.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        Label {
            Layout.alignment: Qt.AlignCenter

            text: "Something went wrong"
            font: fontMetrics.font
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
        }

        ListView {
            id: textView
            readonly property int digitCount: String(count).length + 1
            readonly property real numberWidth:
                fontMetrics.advanceWidth("0".repeat(Math.max(digitCount, 3)))

            model: root.controller.contentLines
            clip: true
            contentWidth: numberWidth + 12 + model.maxLength * fontMetrics.averageCharacterWidth

            boundsBehavior: Flickable.StopAtBounds
            flickableDirection: Flickable.HorizontalAndVerticalFlick

            ScrollBar.vertical: ScrollBar {}
            ScrollBar.horizontal: ScrollBar {
                leftPadding: textView.numberWidth + 12
            }

            delegate: Item {
                id: line
                required property int index
                required property string contentLine

                width: textView.contentWidth
                height: codeLabel.implicitHeight

                Label {
                    id: codeLabel
                    x: textView.numberWidth + 12
                    text: line.contentLine
                    font: fontMetrics.font
                }

                Rectangle {
                    x: textView.contentX
                    width: textView.numberWidth + 8
                    height: line.height
                    color: "#303030"

                    Label {
                        width: textView.numberWidth
                        horizontalAlignment: Text.AlignRight
                        text: line.index + 1
                        font: fontMetrics.font
                        opacity: 0.5
                    }
                }
            }
        }
    }

    FontMetrics {
        id: fontMetrics
        font.family: "monospace"
    }

    Component.onCompleted: {
        root.controller.load();
    }

}
