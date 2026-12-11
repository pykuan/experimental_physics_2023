CXX = g++
CXXFLAGS = -std=c++17 -O2 -Wall -fopenmp
CXXFLAGS += $(shell pkg-config --cflags opencv4)
LDLIBS = $(shell pkg-config --libs opencv4)

TARGET = test_cv2_video
SRC = test_cv2_video.cpp

all: $(TARGET)

$(TARGET): $(SRC)
	$(CXX) $(CXXFLAGS) $(SRC) -o $(TARGET) $(LDLIBS)

run: $(TARGET)
	OMP_NUM_THREADS=4 ./$(TARGET)

clean:
	rm -f $(TARGET)