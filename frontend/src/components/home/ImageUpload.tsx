import { useCallback, useState, useRef } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, Camera, Image } from 'lucide-react';
import Button from '../common/Button';
import Card from '../common/Card';

interface ImageUploadProps {
  onImageSelected: (file: File) => void;
  isLoading?: boolean;
}

export default function ImageUpload({ onImageSelected, isLoading = false }: ImageUploadProps) {
  const [preview, setPreview] = useState<string | null>(null);
  const cameraInputRef = useRef<HTMLInputElement>(null);
  const galleryInputRef = useRef<HTMLInputElement>(null);

  const handleFileSelect = useCallback((file: File) => {
    const reader = new FileReader();
    reader.onload = (e) => {
      setPreview(e.target?.result as string);
    };
    reader.readAsDataURL(file);
    onImageSelected(file);
  }, [onImageSelected]);

  const onDrop = useCallback((acceptedFiles: File[]) => {
    if (acceptedFiles.length > 0) {
      handleFileSelect(acceptedFiles[0]);
    }
  }, [handleFileSelect]);

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      handleFileSelect(files[0]);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png', '.gif', '.webp']
    },
    maxSize: 10 * 1024 * 1024, // 10MB
  });

  return (
    <Card>
      {preview ? (
        <div className="space-y-4">
          <img src={preview} alt="Preview" className="w-full h-auto max-h-96 object-cover rounded-lg" />
          <Button
            fullWidth
            isLoading={isLoading}
            onClick={() => {
              setPreview(null);
            }}
            disabled={isLoading}
          >
            Analyze Image
          </Button>
        </div>
      ) : (
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
            isDragActive
              ? 'border-primary bg-primary bg-opacity-5'
              : 'border-gray-300 dark:border-gray-700 hover:border-primary'
          }`}
        >
          <input {...getInputProps()} />
          <div className="flex justify-center mb-4">
            {isDragActive ? (
              <Upload className="w-12 h-12 text-primary" />
            ) : (
              <Image className="w-12 h-12 text-gray-400" />
            )}
          </div>
          <p className="text-lg font-medium mb-2">
            {isDragActive ? 'Drop image here' : 'Drag image here or click to select'}
          </p>
          <p className="text-sm text-gray-500">PNG, JPG, GIF, WebP up to 10MB</p>
        </div>
      )}

      <div className="mt-6 space-y-3">
        <div className="text-sm text-gray-600 dark:text-gray-400">
          <p className="font-medium mb-2">Or use:</p>
          <div className="flex gap-2">
            <input
              ref={cameraInputRef}
              type="file"
              accept="image/*"
              capture="environment"
              onChange={handleInputChange}
              className="hidden"
            />
            <Button
              variant="secondary"
              size="sm"
              fullWidth
              className="flex gap-2"
              onClick={() => cameraInputRef.current?.click()}
            >
              <Camera className="w-4 h-4" />
              Camera
            </Button>
            <input
              ref={galleryInputRef}
              type="file"
              accept="image/*"
              onChange={handleInputChange}
              className="hidden"
            />
            <Button
              variant="secondary"
              size="sm"
              fullWidth
              className="flex gap-2"
              onClick={() => galleryInputRef.current?.click()}
            >
              <Image className="w-4 h-4" />
              Gallery
            </Button>
          </div>
        </div>
      </div>
    </Card>
  );
}
