{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "85e471fd-4287-424b-b72d-3d3010daa7a7",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'matplotlib'",
     "output_type": "error",
     "traceback": [
      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
      "\u001b[31mModuleNotFoundError\u001b[39m                       Traceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[1]\u001b[39m\u001b[32m, line 2\u001b[39m\n\u001b[32m      1\u001b[39m \u001b[38;5;28;01mimport\u001b[39;00m math\n\u001b[32m----> \u001b[39m\u001b[32m2\u001b[39m \u001b[38;5;28;01mimport\u001b[39;00m matplotlib.pyplot \u001b[38;5;28;01mas\u001b[39;00m plt\n\u001b[32m      3\u001b[39m \n\u001b[32m      4\u001b[39m \u001b[38;5;28;01mdef\u001b[39;00m dda_line(x1,y1,x2,y2):\n\u001b[32m      5\u001b[39m     dx=x2-x1\n",
      "\u001b[31mModuleNotFoundError\u001b[39m: No module named 'matplotlib'"
     ]
    }
   ],
   "source": [
    "import math\n",
    "import matplotlib.pyplot as plt\n",
    "\n",
    "def dda_line(x1,y1,x2,y2):\n",
    "    dx=x2-x1\n",
    "    dy=y2-y1\n",
    "\n",
    "    \n",
    "    steps = max(abs(dx) , abs(dy))\n",
    "\n",
    "    x_inc = dx / steps\n",
    "    y_inc = dy / steps\n",
    "\n",
    "    x = x1\n",
    "    y = y1\n",
    "\n",
    "    points = []\n",
    "\n",
    "    for i in range(steps + 1):\n",
    "        points.append((round(x),round(y)))\n",
    "        x = x + x_inc\n",
    "        y = y + y_inc\n",
    "\n",
    "    return points\n",
    "def plot_line(points, x1, y1, x2, y2):\n",
    "    x_points = [p[0] for p in points]\n",
    "    y_points = [p[1] for p in points]\n",
    "\n",
    "    plt.plot(x_points, y_points, 'ro-')\n",
    "    plt.title(\"DDA Line Drawing Algortihm\")\n",
    "    plt.xlabel(\"X-axis\")\n",
    "    plt.ylabel(\"y-axis\")\n",
    "    plt.grid(True)\n",
    "    plt.axis('equal')\n",
    "    plt.show()\n",
    "\n",
    "    \n",
    "x1=int(input(\"Enter x1: \"))\n",
    "y1=int(input(\"Enter y1: \"))\n",
    "x2=int(input(\"Enter x2: \"))\n",
    "y2=int(input(\"Enter y2: \"))\n",
    "\n",
    "pts=dda_line(x1, y1, x2, y2)\n",
    "\n",
    "plot_line(pts, x1, y1, x2, y2)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c3cf59bb-6809-4e0d-bd2b-4c3f6cee500b",
   "metadata": {},
   "outputs": [],
   "source": [
    "%pip install matplotlib"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "40b90de3-8d22-4168-8ded-c09d737553e8",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'matplotlib'",
     "output_type": "error",
     "traceback": [
      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
      "\u001b[31mModuleNotFoundError\u001b[39m                       Traceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[1]\u001b[39m\u001b[32m, line 1\u001b[39m\n\u001b[32m----> \u001b[39m\u001b[32m1\u001b[39m \u001b[38;5;28;01mimport\u001b[39;00m matplotlib.pyplot \u001b[38;5;28;01mas\u001b[39;00m plt\n\u001b[32m      2\u001b[39m \n\u001b[32m      3\u001b[39m print(\u001b[33m\"Matplotlib installed successfully!\"\u001b[39m)\n",
      "\u001b[31mModuleNotFoundError\u001b[39m: No module named 'matplotlib'"
     ]
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "print(\"Matplotlib installed successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "7d0ce28d-91f1-4248-ad5d-9b24316248df",
   "metadata": {},
   "outputs": [],
   "source": [
    "%pip install matplotlib"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "286f8ff7-1bfb-47e3-ab13-e0d79397e0c3",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'matplotlib'",
     "output_type": "error",
     "traceback": [
      "\u001b[31m---------------------------------------------------------------------------\u001b[39m",
      "\u001b[31mModuleNotFoundError\u001b[39m                       Traceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[1]\u001b[39m\u001b[32m, line 1\u001b[39m\n\u001b[32m----> \u001b[39m\u001b[32m1\u001b[39m \u001b[38;5;28;01mimport\u001b[39;00m matplotlib.pyplot \u001b[38;5;28;01mas\u001b[39;00m plt\n\u001b[32m      2\u001b[39m \n\u001b[32m      3\u001b[39m print(\u001b[33m\"Matplotlib is working!\"\u001b[39m)\n",
      "\u001b[31mModuleNotFoundError\u001b[39m: No module named 'matplotlib'"
     ]
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "print(\"Matplotlib is working!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "3179c7e9-b760-4f40-972c-21ba704432c4",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "C:\\Users\\hamal\\AppData\\Local\\Programs\\Python\\Python314\\python.exe\n"
     ]
    }
   ],
   "source": [
    "import sys\n",
    "print(sys.executable)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f8dd0586-4da9-4168-a6aa-81ba623fea29",
   "metadata": {},
   "outputs": [],
   "source": [
    "%pip install --upgrade pip"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4e2566e8-b97f-4f9e-8264-de8777c8a2f1",
   "metadata": {},
   "outputs": [],
   "source": [
    "%pip install matplotlib"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "1c2ed67c-6402-4a2f-9e57-3d36619a3bc3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "C:\\Users\\hamal\\AppData\\Local\\Programs\\Python\\Python314\\python.exe\n"
     ]
    }
   ],
   "source": [
    "import sys\n",
    "\n",
    "print(sys.executable)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "c079b6ee-888c-4058-9857-016bd1287caf",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "^C\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "%pip install matplotlib"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "2b8c05a9-bdbf-423f-9a74-b5803131ed39",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'matplotlib'",
     "output_type": "error",
     "traceback": [
      "\u001b[31m--------------------------------------------------\u001b[39m",
      "\u001b[31mModuleNotFoundError\u001b[39mTraceback (most recent call last)",
      "\u001b[36mCell\u001b[39m\u001b[36m \u001b[39m\u001b[32mIn[1]\u001b[39m\u001b[32m, line 1\u001b[39m\n\u001b[32m----> \u001b[39m\u001b[32m1\u001b[39m \u001b[38;5;28;01mimport\u001b[39;00m matplotlib.pyplot \u001b[38;5;28;01mas\u001b[39;00m plt\n\u001b[32m      2\u001b[39m print(\u001b[33m\"Matplotlib installed successfully!\"\u001b[39m)\n",
      "\u001b[31mModuleNotFoundError\u001b[39m: No module named 'matplotlib'"
     ]
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "print(\"Matplotlib installed successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "155ec317-f3e4-4711-9494-d75bd16f209e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Matplotlib installed successfully!\n"
     ]
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "print(\"Matplotlib installed successfully!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "e46cafc6-ab65-43b3-b2cd-1fa467dd6f08",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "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",
      "text/plain": [
       "<Figure size 640x480 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "x = [1, 2, 3, 4, 5]\n",
    "y = [10, 20, 30, 40, 50]\n",
    "\n",
    "plt.plot(x, y)\n",
    "\n",
    "plt.xlabel(\"X-axis\")\n",
    "plt.ylabel(\"Y-axis\")\n",
    "plt.title(\"My First Graph\")\n",
    "\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2e2d3eee-1c8c-4b85-b1fe-c9de2413888e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
