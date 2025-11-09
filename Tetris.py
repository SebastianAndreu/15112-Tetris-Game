#################################################
#Tetris!
# Your name: Sebastian Andreu
# Your andrew id: sandreu
#################################################

import math, copy, random
from cmu_112_graphics import *

#######
#TETRIS
#######

def playTetris():
    rows, cols, cellSize, margin = gameDimensions()
    width = (2 * margin) + (cellSize * cols)
    height = (2 * margin) + (cellSize * rows)
    runApp(width=width, height=height)

def gameDimensions():
    rows = 25
    cols = 10
    cellSize = 20
    margin = 25
    return (rows, cols, cellSize, margin)

def appStarted(app):
    app.rows, app.cols, app.cellSize, app.margin = gameDimensions()
    app.width = (2 * app.margin) + (app.cellSize * app.cols)
    app.height = (2 * app.margin) + (app.cellSize * app.rows)
    app.emptyColor = "blue"
    app.board = []
    for i in range(app.rows):
        app.board += [[app.emptyColor] * app.cols]
    boardPieces(app)
    newFallingPiece(app)
    app.isGameOver = False
    app.score = 0
    app.timerDelay = 300

def boardPieces(app):
    # Seven "standard" pieces (tetrominoes)
    iPiece = [
        [  True,  True,  True,  True ]
    ]
    jPiece = [
        [  True, False, False ],
        [  True,  True,  True ]
    ]
    lPiece = [
        [ False, False,  True ],
        [  True,  True,  True ]
    ]
    oPiece = [
        [  True,  True ],
        [  True,  True ]
    ]
    sPiece = [
        [ False,  True,  True ],
        [  True,  True, False ]
    ]

    tPiece = [
        [ False,  True, False ],
        [  True,  True,  True ]
    ]

    zPiece = [
        [  True,  True, False ],
        [ False,  True,  True ]
    ]
    app.tetrisPieces = [ iPiece, jPiece, lPiece, oPiece, 
                        sPiece, tPiece, zPiece ]
    app.tetrisPieceColors = [ "red", "yellow", "magenta", "pink", "cyan",
                                 "green", "orange" ]

def newFallingPiece(app):
    randomIndex = random.randint(0, len(app.tetrisPieces) - 1)
    app.fallingPiece = app.tetrisPieces[randomIndex]
    app.fallingPieceColor = app.tetrisPieceColors[randomIndex]
    app.fallingPieceRow = 0
    app.numFallingPieceRows = len(app.fallingPiece)
    app.numFallingPieceCols = len(app.fallingPiece[0])
    app.fallingPieceCol = app.cols//2 - app.numFallingPieceCols//2

def fallingPieceIsLegal(app, row, col):
    initialRow = app.fallingPieceRow
    initialCol = app.fallingPieceCol
    for i in range(app.numFallingPieceRows):
        for j in range(app.numFallingPieceCols):
            row = initialRow + i
            col = initialCol + j
            if(app.fallingPiece[i][j] == True):
                if(app.rows <= row or row < 0 or
                    app.cols <= col or col < 0 or
                    app.board[row][col] != app.emptyColor):
                    return False
    return True

def moveFallingPiece(app, drow, dcol):
    app.fallingPieceRow += drow
    app.fallingPieceCol += dcol
    if(not fallingPieceIsLegal(app, app.fallingPieceRow, app.fallingPieceCol)):
        app.fallingPieceRow -= drow
        app.fallingPieceCol -= dcol
        return False
    return True

def rotateFallingPiece(app):
    oldPiece = app.fallingPiece
    oldRows = app.numFallingPieceRows
    oldCols = app.numFallingPieceCols
    newRows = oldCols
    newCols = oldRows
    result = []
    for i in range(newRows):
        result += [[None] * newCols]
    i = 0
    j = 0
    for row in range(oldRows):
        for col in range(oldCols-1, -1, -1):
            result[i][j] = oldPiece[row][col]
            i += 1
            if i >= newRows:
                j += 1
                i = 0
    app.fallingPiece = result
    app.numFallingPieceRows = newRows
    app.numFallingPieceCols = newCols
    #steps to chage row and col location after rotation
    oldRow = app.fallingPieceRow 
    oldCenterRow = oldRow + oldRows//2
    newRow = oldCenterRow - newRows//2
    oldCol = app.fallingPieceCol
    oldCenterCol = oldCol + oldCols//2
    newCol = oldCenterCol - newCols//2
    app.fallingPieceRow = newRow 
    app.fallingPieceCol = newCol
    if(not fallingPieceIsLegal(app, app.fallingPieceRow, app.fallingPieceCol)):
        app.fallingPiece = oldPiece
        app.numFallingPieceRows = oldRows
        app.numFallingPieceCols = oldCols
        app.fallingPieceRow = oldRow
        app.fallingPieceCol = oldCol

def timerFired(app):
    if(app.isGameOver):
        return
    if(moveFallingPiece(app, +1, 0) == False):
        placeFallingPiece(app)
        newFallingPiece(app)
        if(not fallingPieceIsLegal(app, app.fallingPieceRow, 
                        app.fallingPieceCol)):
            app.isGameOver = True

def placeFallingPiece(app):
    initialRow = app.fallingPieceRow
    initialCol = app.fallingPieceCol
    for i in range(app.numFallingPieceRows):
        for j in range(app.numFallingPieceCols):
            if app.fallingPiece[i][j] == True:
                row = initialRow + i
                col = initialCol + j
                app.board[row][col] = app.fallingPieceColor
    removeFullRows(app)

def keyPressed(app, event):
    if event.key == 'r':
        appStarted(app)
    if(app.isGameOver):
        return
    if event.key == 'Down':
        moveFallingPiece(app, +1, 0)
    elif event.key == 'Up':
        rotateFallingPiece(app)
    elif event.key == 'Right':
        moveFallingPiece(app, 0, +1)
    elif event.key == 'Left':
        moveFallingPiece(app, 0, -1)
    elif event.key == "Space": #hard-drop
        while(fallingPieceIsLegal(app, app.fallingPieceRow, 
               app.fallingPieceCol)):
            app.fallingPieceRow += 1
        app.fallingPieceRow -= 1

def removeFullRows(app):
    count = 0 #count number of not full rows
    newBoard = []
    for row in app.board:
        for col in row:
            if col == app.emptyColor:
                newBoard.append(row)
                count += 1
                break
    if(count != app.rows): #add empty rows to top
        for i in range(app.rows - count):
            emptyRow = [app.emptyColor] * app.cols
            newBoard.insert(0, emptyRow)
    app.board = newBoard
    app.score += ((app.rows - count)**2)

def getCellBounds(app, row, col):
    x0 = app.margin + (app.cellSize * col)
    y0 = app.margin + (app.cellSize * row)
    x1 = app.margin + (app.cellSize * (col + 1))
    y1 = app.margin + (app.cellSize * (row + 1))
    return (x0, y0, x1, y1)


def drawCell(app, canvas, row, col, color):
    x0, y0, x1, y1 = getCellBounds(app, row, col)
    canvas.create_rectangle(x0, y0, x1, y1, fill = color, 
                outline = 'black', width = 3)

def drawBoard(app, canvas):
    for row in range(app.rows):
        for col in range(app.cols):
            drawCell(app, canvas, row, col, app.board[row][col])

def drawFallingPiece(app, canvas):
    initialRow = app.fallingPieceRow
    initialCol = app.fallingPieceCol
    for i in range(app.numFallingPieceRows):
        for j in range(app.numFallingPieceCols):
            if app.fallingPiece[i][j] == True:
                row = initialRow + i
                col = initialCol + j
                drawCell(app, canvas, row, col, app.fallingPieceColor)

def drawGameOver(app, canvas):
    if(app.isGameOver):
        x0 = app.margin
        y0 = app.margin + (app.cellSize * 1)
        x1 = app.margin + (app.cellSize * app.cols)
        y1 = app.margin + (app.cellSize * 4)
        textHeight = ((y0 + y1) / 2 ) - app.cellSize/2 + 3
        canvas.create_rectangle(x0, y0, x1, y1, fill = 'black')
        canvas.create_text(app.width/2, textHeight, text = 'Game Over!',
                            fill = 'yellow', font = 'Helvetica 20 bold')
        canvas.create_text(app.width/2, textHeight + app.cellSize, 
                        text = 'Press r to restart', fill = 'yellow', 
                        font = 'Helvetica 10 bold')


def redrawAll(app, canvas):
    canvas.create_rectangle(0, 0, app.width, app.height, fill = 'orange')
    canvas.create_text(app.width/2, app.margin/2, text = f'Score: {app.score}',
                        fill = 'black', font = 'Helvetica 15 bold')
    drawBoard(app, canvas)
    drawFallingPiece(app, canvas)
    drawGameOver(app, canvas)

#################################################
# main
#################################################

def main():
    playTetris()

if __name__ == '__main__':
    main()
